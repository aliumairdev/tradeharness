class TradeHarnessError(Exception):
    """Base exception for expected TradeHarness failures."""


class NotFoundError(TradeHarnessError):
    """Raised when a persisted object cannot be found."""


class SafetyError(TradeHarnessError):
    """Raised when a safety boundary blocks an action."""


class ProviderUnavailableError(TradeHarnessError):
    """Raised when an optional provider is not enabled or unavailable."""


class ValidationBoundaryError(TradeHarnessError):
    """Raised when external data fails strict validation."""

