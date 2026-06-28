from decimal import Decimal
from pathlib import Path

import pytest

from tradeharness.adapters.audit.jsonl import JsonlAuditLog
from tradeharness.adapters.stores.memory import MemoryEventStore
from tradeharness.domain.enums import DecisionAction, OrderSide, OrderType, SignalSide
from tradeharness.domain.models import DecisionResult, MarketEvent
from tradeharness.utils.ids import new_id
from tradeharness.utils.time import utc_now


@pytest.fixture
def store():
    store = MemoryEventStore()
    store.initialize()
    return store


@pytest.fixture
def audit(tmp_path: Path):
    return JsonlAuditLog(tmp_path / "audit.jsonl")


@pytest.fixture
def market_event():
    now = utc_now()
    return MarketEvent(
        event_id="evt_test",
        source_id="test",
        source_type="unit",
        symbol="AAPL",
        timeframe="1D",
        signal_type="breakout",
        side=SignalSide.BUY,
        observed_at=now,
        received_at=now,
        price=Decimal("100"),
        payload_hash="hash_test",
        raw_payload={"symbol": "AAPL"},
    )


def make_trade_decision(event_id: str = "evt_test", symbol: str = "AAPL", quantity: str = "1") -> DecisionResult:
    return DecisionResult(
        decision_id=new_id("dec"),
        event_id=event_id,
        provider_id="test",
        action=DecisionAction.TRADE,
        side=OrderSide.BUY,
        symbol=symbol,
        quantity=Decimal(quantity),
        order_type=OrderType.MARKET,
        limit_price=None,
        stop_loss=None,
        take_profit=None,
        confidence=Decimal("0.8"),
        rationale="test",
        created_at=utc_now(),
    )

