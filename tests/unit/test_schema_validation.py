from decimal import Decimal

import pytest
from pydantic import ValidationError

from tradeharness.domain.enums import DecisionAction, OrderSide
from tradeharness.schemas.decision import DecisionResultSchema
from tradeharness.schemas.signal import SignalInput
from tradeharness.utils.time import utc_now


def test_signal_schema_validates_and_normalizes_symbol():
    signal = SignalInput.model_validate(
        {
            "symbol": " aapl ",
            "timeframe": "1D",
            "signal_type": "breakout",
            "side": "buy",
            "observed_at": utc_now(),
            "price": "100.50",
        }
    )

    assert signal.symbol == "AAPL"
    assert signal.price == Decimal("100.50")


def test_signal_schema_rejects_invalid_price():
    with pytest.raises(Exception):
        SignalInput.model_validate(
            {
                "symbol": "AAPL",
                "timeframe": "1D",
                "signal_type": "breakout",
                "side": "buy",
                "observed_at": utc_now(),
                "price": "not-a-price",
            }
        )


def test_decision_schema_requires_trade_fields():
    with pytest.raises(ValidationError):
        DecisionResultSchema.model_validate(
            {
                "decision_id": "dec_1",
                "event_id": "evt_1",
                "provider_id": "manual",
                "action": DecisionAction.TRADE,
                "side": OrderSide.BUY,
                "symbol": "AAPL",
                "confidence": Decimal("0.5"),
                "rationale": "missing quantity and order type",
                "created_at": utc_now(),
            }
        )

