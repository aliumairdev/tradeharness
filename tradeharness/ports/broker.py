from typing import Protocol


class Broker(Protocol):
    @property
    def broker_id(self) -> str: ...

