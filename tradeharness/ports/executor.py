from typing import Protocol

from tradeharness.domain.models import ExecutionResult, StagedOrder


class Executor(Protocol):
    @property
    def executor_id(self) -> str: ...

    def execute(self, approved_order: StagedOrder) -> ExecutionResult: ...

