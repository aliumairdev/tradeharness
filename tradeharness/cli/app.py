from decimal import Decimal
from pathlib import Path
from typing import Any

import typer

from tradeharness.adapters.audit.jsonl import JsonlAuditLog
from tradeharness.adapters.decision_providers.claude_cli import ClaudeCliDecisionProvider
from tradeharness.adapters.decision_providers.codex_cli import CodexCliDecisionProvider
from tradeharness.adapters.decision_providers.manual import ManualDecisionProvider, SimulatedDecisionProvider
from tradeharness.adapters.executors.manual_tradingview import ManualTradingViewExecutor
from tradeharness.adapters.executors.simulated import SimulatedExecutor
from tradeharness.adapters.signal_sources.json_file import JsonFileSignalSource
from tradeharness.adapters.stores.sqlite import SQLiteEventStore
from tradeharness.application.approve_order import approve_order, reject_order
from tradeharness.application.execute_order import execute_order
from tradeharness.application.ingest_signal import ingest_signal_file
from tradeharness.application.kill_switch import get_kill_switch, set_kill_switch
from tradeharness.application.request_decision import request_decision
from tradeharness.application.run_risk_checks import run_risk_checks
from tradeharness.domain.enums import DecisionAction, OrderSide, OrderType
from tradeharness.domain.errors import TradeHarnessError
from tradeharness.infrastructure.settings import load_config, write_default_config
from tradeharness.skills.registry import SkillRegistry
from tradeharness.tools.registry import ToolRegistry
from tradeharness.utils.json import to_jsonable

app = typer.Typer(help="Safety-first local AI trading harness.")
signal_app = typer.Typer(help="Ingest market signals.")
events_app = typer.Typer(help="Inspect market events.")
orders_app = typer.Typer(help="Manage staged orders.")
kill_switch_app = typer.Typer(help="Manage the global kill switch.")
tools_app = typer.Typer(help="Inspect and run local tools.")
skills_app = typer.Typer(help="Inspect and run local skills.")
config_app = typer.Typer(help="Inspect local config.")

app.add_typer(signal_app, name="signal")
app.add_typer(events_app, name="events")
app.add_typer(orders_app, name="orders")
app.add_typer(kill_switch_app, name="kill-switch")
app.add_typer(tools_app, name="tools")
app.add_typer(skills_app, name="skills")
app.add_typer(config_app, name="config")


def runtime() -> tuple[Any, SQLiteEventStore, JsonlAuditLog]:
    config = load_config()
    store = SQLiteEventStore(config.storage.database_path)
    store.initialize()
    audit = JsonlAuditLog(config.storage.audit_log_path)
    return config, store, audit


def print_obj(value: object) -> None:
    typer.echo(to_jsonable(value))


@app.command()
def init(config_path: Path = typer.Option(Path("tradeharness.yml"), "--config-path")) -> None:
    target = write_default_config(config_path)
    config, store, _audit = runtime()
    store.initialize()
    Path(config.storage.database_path).parent.mkdir(parents=True, exist_ok=True)
    typer.echo(f"initialized config={target} database={config.storage.database_path}")


@signal_app.command("file")
def signal_file(path: Path) -> None:
    _config, store, audit = runtime()
    event = ingest_signal_file(path, JsonFileSignalSource(), store, audit)
    typer.echo(event.event_id)


@events_app.command("list")
def events_list() -> None:
    _config, store, _audit = runtime()
    for event in store.list_events():
        typer.echo(f"{event.event_id} {event.symbol} {event.side.value} {event.price}")


@events_app.command("show")
def events_show(event_id: str) -> None:
    _config, store, _audit = runtime()
    print_obj(store.get_event(event_id))


def provider_for(name: str, **manual_options: object):
    config, _store, _audit = runtime()
    if name == "manual":
        return ManualDecisionProvider(**manual_options)
    if name == "simulated":
        return SimulatedDecisionProvider()
    if name == "codex":
        return CodexCliDecisionProvider(enabled=config.providers.codex_enabled)
    if name == "claude":
        return ClaudeCliDecisionProvider(enabled=config.providers.claude_enabled)
    raise typer.BadParameter(f"unknown provider {name}")


@app.command()
def decide(
    event_id: str,
    provider: str = typer.Option("manual", "--provider"),
    action: DecisionAction = typer.Option(DecisionAction.NO_TRADE, "--action"),
    side: OrderSide | None = typer.Option(None, "--side"),
    quantity: str | None = typer.Option(None, "--quantity"),
    order_type: OrderType | None = typer.Option(None, "--order-type"),
    limit_price: str | None = typer.Option(None, "--limit-price"),
    confidence: str = typer.Option("0.5", "--confidence"),
    rationale: str = typer.Option("Manual decision entered locally.", "--rationale"),
) -> None:
    _config, store, audit = runtime()
    decision_provider = provider_for(
        provider,
        action=action,
        side=side,
        quantity=Decimal(quantity) if quantity is not None else None,
        order_type=order_type,
        limit_price=Decimal(limit_price) if limit_price is not None else None,
        confidence=Decimal(confidence),
        rationale=rationale,
    )
    decision = request_decision(event_id, decision_provider, store, audit)
    typer.echo(decision.decision_id)


@app.command("risk-check")
def risk_check(event_id: str) -> None:
    config, store, audit = runtime()
    risk_check_result, order = run_risk_checks(event_id, config.risk, store, audit)
    if order:
        typer.echo(f"{risk_check_result.status.value} staged {order.order_id}")
    else:
        typer.echo(risk_check_result.status.value)


@orders_app.command("list")
def orders_list() -> None:
    _config, store, _audit = runtime()
    for order in store.list_orders():
        typer.echo(f"{order.order_id} {order.symbol} {order.side.value} {order.quantity} {order.status.value}")


@orders_app.command("show")
def orders_show(order_id: str) -> None:
    _config, store, _audit = runtime()
    print_obj(store.get_staged_order(order_id))


@orders_app.command("approve")
def orders_approve(order_id: str) -> None:
    _config, store, audit = runtime()
    order = approve_order(order_id, store, audit)
    typer.echo(order.status.value)


@orders_app.command("reject")
def orders_reject(order_id: str, reason: str = typer.Option("rejected manually", "--reason")) -> None:
    _config, store, audit = runtime()
    order = reject_order(order_id, store, audit, reason)
    typer.echo(order.status.value)


@app.command()
def execute(order_id: str, executor: str = typer.Option("manual-tradingview", "--executor")) -> None:
    _config, store, audit = runtime()
    if executor == "manual-tradingview":
        selected = ManualTradingViewExecutor()
    elif executor == "simulated":
        selected = SimulatedExecutor()
    else:
        raise typer.BadParameter(f"unknown or unavailable executor {executor}")
    result = execute_order(order_id, selected, store, audit)
    typer.echo(result.instructions)


@kill_switch_app.command("on")
def kill_switch_on() -> None:
    _config, store, audit = runtime()
    set_kill_switch(True, store, audit)
    typer.echo("on")


@kill_switch_app.command("off")
def kill_switch_off() -> None:
    _config, store, audit = runtime()
    set_kill_switch(False, store, audit)
    typer.echo("off")


@kill_switch_app.command("status")
def kill_switch_status() -> None:
    _config, store, _audit = runtime()
    typer.echo("on" if get_kill_switch(store) else "off")


@tools_app.command("list")
def tools_list() -> None:
    for tool in ToolRegistry().list():
        typer.echo(f"{tool.tool_id} {tool.permission_level.value}")


@tools_app.command("inspect")
def tools_inspect(tool_id: str) -> None:
    tool = ToolRegistry().get(tool_id)
    print_obj(tool)


@tools_app.command("run")
def tools_run(tool_id: str, input: Path = typer.Option(..., "--input")) -> None:
    import json

    payload = json.loads(input.read_text(encoding="utf-8"))
    result = ToolRegistry().get(tool_id).run(payload)
    print_obj(result)


@skills_app.command("list")
def skills_list() -> None:
    for skill in SkillRegistry().list():
        typer.echo(skill.skill_id)


@skills_app.command("inspect")
def skills_inspect(skill_id: str) -> None:
    print_obj(SkillRegistry().get(skill_id))


@skills_app.command("run")
def skills_run(skill_id: str, event_id: str = typer.Option(..., "--event-id"), provider: str = typer.Option("manual", "--provider")) -> None:
    _config, store, _audit = runtime()
    event = store.get_event(event_id)
    result = SkillRegistry().get(skill_id).run({"event_id": event.event_id, "symbol": event.symbol, "provider": provider})
    print_obj(result)


@config_app.command("show")
def config_show() -> None:
    config = load_config()
    print_obj(config)


@app.command()
def doctor() -> None:
    config, store, _audit = runtime()
    typer.echo(f"database: {config.storage.database_path}")
    typer.echo(f"kill_switch: {'on' if get_kill_switch(store) else 'off'}")
    typer.echo("live_trading: unavailable in v0.1")
    typer.echo(f"configured_live_flag: {config.execution.live_trading_enabled}")


def main() -> None:
    try:
        app()
    except TradeHarnessError as error:
        typer.echo(f"error: {error}", err=True)
        raise typer.Exit(1) from error
