import json
from pathlib import Path

from tradeharness.domain.models import MarketEvent
from tradeharness.schemas.signal import SignalInput
from tradeharness.utils.ids import stable_event_id, stable_hash
from tradeharness.utils.time import utc_now


class JsonFileSignalSource:
    source_id = "json-file"

    def parse_signal(self, input_path: Path) -> MarketEvent:
        payload = json.loads(Path(input_path).read_text(encoding="utf-8"))
        signal = SignalInput.model_validate(payload)
        normalized_payload = signal.model_dump(mode="json")
        return MarketEvent(
            event_id=stable_event_id(normalized_payload),
            source_id=signal.source_id,
            source_type=signal.source_type,
            symbol=signal.symbol,
            timeframe=signal.timeframe,
            signal_type=signal.signal_type,
            side=signal.side,
            observed_at=signal.observed_at,
            received_at=utc_now(),
            price=signal.price,
            payload_hash=stable_hash(normalized_payload),
            raw_payload=payload,
        )

