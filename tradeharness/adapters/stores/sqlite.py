from datetime import datetime
from decimal import Decimal
import json
from pathlib import Path
import sqlite3
from typing import Any

from tradeharness.domain.enums import (
    DecisionAction,
    ExecutionStatus,
    OrderSide,
    OrderStatus,
    OrderType,
    RiskStatus,
    RuleStatus,
    SignalSide,
)
from tradeharness.domain.errors import NotFoundError, SafetyError
from tradeharness.domain.models import (
    DecisionResult,
    ExecutionResult,
    MarketEvent,
    RiskCheck,
    RuleResult,
    StagedOrder,
)
from tradeharness.infrastructure.db.database import connect_sqlite
from tradeharness.utils.json import dumps, to_jsonable
from tradeharness.utils.time import utc_now


class SQLiteEventStore:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def _connect(self) -> sqlite3.Connection:
        return connect_sqlite(self.path)

    def initialize(self) -> None:
        with self._connect() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS market_events (
                  event_id TEXT PRIMARY KEY,
                  source_id TEXT NOT NULL,
                  source_type TEXT NOT NULL,
                  symbol TEXT NOT NULL,
                  timeframe TEXT NOT NULL,
                  signal_type TEXT NOT NULL,
                  side TEXT NOT NULL,
                  observed_at TEXT NOT NULL,
                  received_at TEXT NOT NULL,
                  price TEXT NOT NULL,
                  payload_hash TEXT NOT NULL UNIQUE,
                  raw_payload_json TEXT NOT NULL,
                  created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS decisions (
                  decision_id TEXT PRIMARY KEY,
                  event_id TEXT NOT NULL REFERENCES market_events(event_id),
                  provider_id TEXT NOT NULL,
                  action TEXT NOT NULL,
                  side TEXT,
                  symbol TEXT NOT NULL,
                  quantity TEXT,
                  order_type TEXT,
                  limit_price TEXT,
                  stop_loss TEXT,
                  take_profit TEXT,
                  confidence TEXT NOT NULL,
                  rationale TEXT NOT NULL,
                  created_at TEXT NOT NULL,
                  raw_response_json TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS risk_checks (
                  risk_check_id TEXT PRIMARY KEY,
                  event_id TEXT NOT NULL REFERENCES market_events(event_id),
                  decision_id TEXT NOT NULL REFERENCES decisions(decision_id),
                  status TEXT NOT NULL,
                  rule_results_json TEXT NOT NULL,
                  approved_order_candidate_json TEXT,
                  created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS orders (
                  order_id TEXT PRIMARY KEY,
                  event_id TEXT NOT NULL REFERENCES market_events(event_id),
                  decision_id TEXT NOT NULL REFERENCES decisions(decision_id),
                  risk_check_id TEXT NOT NULL REFERENCES risk_checks(risk_check_id),
                  symbol TEXT NOT NULL,
                  side TEXT NOT NULL,
                  quantity TEXT NOT NULL,
                  order_type TEXT NOT NULL,
                  limit_price TEXT,
                  stop_loss TEXT,
                  take_profit TEXT,
                  status TEXT NOT NULL,
                  created_at TEXT NOT NULL,
                  approved_at TEXT,
                  rejected_at TEXT,
                  status_reason TEXT
                );

                CREATE TABLE IF NOT EXISTS executions (
                  execution_id TEXT PRIMARY KEY,
                  order_id TEXT NOT NULL REFERENCES orders(order_id),
                  executor_id TEXT NOT NULL,
                  status TEXT NOT NULL,
                  instructions TEXT NOT NULL,
                  simulated_fill_price TEXT,
                  executed_at TEXT NOT NULL,
                  created_at TEXT NOT NULL,
                  raw_response_json TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS settings (
                  key TEXT PRIMARY KEY,
                  value_json TEXT NOT NULL,
                  updated_at TEXT NOT NULL
                );
                """
            )

    def save_market_event(self, event: MarketEvent) -> MarketEvent:
        self.initialize()
        with self._connect() as connection:
            connection.execute(
                """
                INSERT OR IGNORE INTO market_events (
                  event_id, source_id, source_type, symbol, timeframe, signal_type,
                  side, observed_at, received_at, price, payload_hash,
                  raw_payload_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    event.event_id,
                    event.source_id,
                    event.source_type,
                    event.symbol,
                    event.timeframe,
                    event.signal_type,
                    event.side.value,
                    event.observed_at.isoformat(),
                    event.received_at.isoformat(),
                    str(event.price),
                    event.payload_hash,
                    dumps(event.raw_payload),
                    utc_now().isoformat(),
                ),
            )
        return self.get_event(event.event_id)

    def already_processed(self, event_id: str) -> bool:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT 1 FROM orders WHERE event_id = ? LIMIT 1",
                (event_id,),
            ).fetchone()
        return row is not None

    def get_event(self, event_id: str) -> MarketEvent:
        row = self._fetch_one("SELECT * FROM market_events WHERE event_id = ?", (event_id,))
        return self._row_to_event(row)

    def list_events(self) -> list[MarketEvent]:
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM market_events ORDER BY received_at DESC"
            ).fetchall()
        return [self._row_to_event(row) for row in rows]

    def save_decision(self, decision: DecisionResult) -> DecisionResult:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO decisions (
                  decision_id, event_id, provider_id, action, side, symbol, quantity,
                  order_type, limit_price, stop_loss, take_profit, confidence,
                  rationale, created_at, raw_response_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    decision.decision_id,
                    decision.event_id,
                    decision.provider_id,
                    decision.action.value,
                    decision.side.value if decision.side else None,
                    decision.symbol,
                    str(decision.quantity) if decision.quantity is not None else None,
                    decision.order_type.value if decision.order_type else None,
                    str(decision.limit_price) if decision.limit_price is not None else None,
                    str(decision.stop_loss) if decision.stop_loss is not None else None,
                    str(decision.take_profit) if decision.take_profit is not None else None,
                    str(decision.confidence),
                    decision.rationale,
                    decision.created_at.isoformat(),
                    dumps(decision),
                ),
            )
        return self.get_decision(decision.decision_id)

    def get_decision(self, decision_id: str) -> DecisionResult:
        row = self._fetch_one("SELECT * FROM decisions WHERE decision_id = ?", (decision_id,))
        return self._row_to_decision(row)

    def get_latest_decision_for_event(self, event_id: str) -> DecisionResult:
        row = self._fetch_one(
            "SELECT * FROM decisions WHERE event_id = ? ORDER BY created_at DESC LIMIT 1",
            (event_id,),
        )
        return self._row_to_decision(row)

    def save_risk_check(self, risk_check: RiskCheck) -> RiskCheck:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO risk_checks (
                  risk_check_id, event_id, decision_id, status, rule_results_json,
                  approved_order_candidate_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    risk_check.risk_check_id,
                    risk_check.event_id,
                    risk_check.decision_id,
                    risk_check.status.value,
                    dumps(risk_check.rule_results),
                    dumps(risk_check.approved_order_candidate)
                    if risk_check.approved_order_candidate is not None
                    else None,
                    risk_check.created_at.isoformat(),
                ),
            )
        return risk_check

    def save_staged_order(self, order: StagedOrder) -> StagedOrder:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO orders (
                  order_id, event_id, decision_id, risk_check_id, symbol, side,
                  quantity, order_type, limit_price, stop_loss, take_profit, status,
                  created_at, approved_at, rejected_at, status_reason
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                self._order_values(order),
            )
        return self.get_staged_order(order.order_id)

    def get_staged_order(self, order_id: str) -> StagedOrder:
        row = self._fetch_one("SELECT * FROM orders WHERE order_id = ?", (order_id,))
        return self._row_to_order(row)

    def list_orders(self) -> list[StagedOrder]:
        with self._connect() as connection:
            rows = connection.execute("SELECT * FROM orders ORDER BY created_at DESC").fetchall()
        return [self._row_to_order(row) for row in rows]

    def update_order_status(
        self, order_id: str, status: OrderStatus, reason: str | None = None
    ) -> StagedOrder:
        order = self.get_staged_order(order_id)
        if order.status in {OrderStatus.REJECTED, OrderStatus.EXECUTED}:
            raise SafetyError(f"cannot update terminal order {order_id}")
        now = utc_now().isoformat()
        approved_at = now if status == OrderStatus.APPROVED else order.approved_at
        rejected_at = now if status == OrderStatus.REJECTED else order.rejected_at
        with self._connect() as connection:
            connection.execute(
                """
                UPDATE orders
                SET status = ?, approved_at = ?, rejected_at = ?, status_reason = ?
                WHERE order_id = ?
                """,
                (
                    status.value,
                    approved_at if isinstance(approved_at, str) or approved_at is None else approved_at.isoformat(),
                    rejected_at if isinstance(rejected_at, str) or rejected_at is None else rejected_at.isoformat(),
                    reason,
                    order_id,
                ),
            )
        return self.get_staged_order(order_id)

    def save_execution(self, execution: ExecutionResult) -> ExecutionResult:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO executions (
                  execution_id, order_id, executor_id, status, instructions,
                  simulated_fill_price, executed_at, created_at, raw_response_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    execution.execution_id,
                    execution.order_id,
                    execution.executor_id,
                    execution.status.value,
                    execution.instructions,
                    str(execution.simulated_fill_price)
                    if execution.simulated_fill_price is not None
                    else None,
                    execution.executed_at.isoformat(),
                    utc_now().isoformat(),
                    dumps(execution),
                ),
            )
            connection.execute(
                "UPDATE orders SET status = ? WHERE order_id = ?",
                (OrderStatus.EXECUTED.value, execution.order_id),
            )
        return execution

    def count_orders_for_day(self, day: str) -> int:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT COUNT(*) AS count FROM orders WHERE substr(created_at, 1, 10) = ?",
                (day,),
            ).fetchone()
        return int(row["count"])

    def get_setting(self, key: str, default: object | None = None) -> object | None:
        with self._connect() as connection:
            row = connection.execute("SELECT value_json FROM settings WHERE key = ?", (key,)).fetchone()
        if row is None:
            return default
        return json.loads(row["value_json"])

    def set_setting(self, key: str, value: object) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO settings (key, value_json, updated_at)
                VALUES (?, ?, ?)
                ON CONFLICT(key) DO UPDATE SET value_json = excluded.value_json, updated_at = excluded.updated_at
                """,
                (key, json.dumps(to_jsonable(value)), utc_now().isoformat()),
            )

    def _fetch_one(self, query: str, params: tuple[object, ...]) -> sqlite3.Row:
        with self._connect() as connection:
            row = connection.execute(query, params).fetchone()
        if row is None:
            raise NotFoundError("record not found")
        return row

    def _row_to_event(self, row: sqlite3.Row) -> MarketEvent:
        return MarketEvent(
            event_id=row["event_id"],
            source_id=row["source_id"],
            source_type=row["source_type"],
            symbol=row["symbol"],
            timeframe=row["timeframe"],
            signal_type=row["signal_type"],
            side=SignalSide(row["side"]),
            observed_at=datetime.fromisoformat(row["observed_at"]),
            received_at=datetime.fromisoformat(row["received_at"]),
            price=Decimal(row["price"]),
            payload_hash=row["payload_hash"],
            raw_payload=json.loads(row["raw_payload_json"]),
        )

    def _row_to_decision(self, row: sqlite3.Row) -> DecisionResult:
        return DecisionResult(
            decision_id=row["decision_id"],
            event_id=row["event_id"],
            provider_id=row["provider_id"],
            action=DecisionAction(row["action"]),
            side=OrderSide(row["side"]) if row["side"] else None,
            symbol=row["symbol"],
            quantity=Decimal(row["quantity"]) if row["quantity"] else None,
            order_type=OrderType(row["order_type"]) if row["order_type"] else None,
            limit_price=Decimal(row["limit_price"]) if row["limit_price"] else None,
            stop_loss=Decimal(row["stop_loss"]) if row["stop_loss"] else None,
            take_profit=Decimal(row["take_profit"]) if row["take_profit"] else None,
            confidence=Decimal(row["confidence"]),
            rationale=row["rationale"],
            created_at=datetime.fromisoformat(row["created_at"]),
        )

    def _row_to_order(self, row: sqlite3.Row) -> StagedOrder:
        return StagedOrder(
            order_id=row["order_id"],
            event_id=row["event_id"],
            decision_id=row["decision_id"],
            risk_check_id=row["risk_check_id"],
            symbol=row["symbol"],
            side=OrderSide(row["side"]),
            quantity=Decimal(row["quantity"]),
            order_type=OrderType(row["order_type"]),
            limit_price=Decimal(row["limit_price"]) if row["limit_price"] else None,
            stop_loss=Decimal(row["stop_loss"]) if row["stop_loss"] else None,
            take_profit=Decimal(row["take_profit"]) if row["take_profit"] else None,
            status=OrderStatus(row["status"]),
            created_at=datetime.fromisoformat(row["created_at"]),
            approved_at=datetime.fromisoformat(row["approved_at"]) if row["approved_at"] else None,
            rejected_at=datetime.fromisoformat(row["rejected_at"]) if row["rejected_at"] else None,
            status_reason=row["status_reason"],
        )

    def _order_values(self, order: StagedOrder) -> tuple[object, ...]:
        return (
            order.order_id,
            order.event_id,
            order.decision_id,
            order.risk_check_id,
            order.symbol,
            order.side.value,
            str(order.quantity),
            order.order_type.value,
            str(order.limit_price) if order.limit_price is not None else None,
            str(order.stop_loss) if order.stop_loss is not None else None,
            str(order.take_profit) if order.take_profit is not None else None,
            order.status.value,
            order.created_at.isoformat(),
            order.approved_at.isoformat() if order.approved_at else None,
            order.rejected_at.isoformat() if order.rejected_at else None,
            order.status_reason,
        )


class MemoryEventStore(SQLiteEventStore):
    def __init__(self) -> None:
        super().__init__(":memory:")

