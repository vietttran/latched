"""Public exception hierarchy for latched."""


class LatchedError(Exception):
    """Base class for all latched exceptions."""


class ConfigurationError(LatchedError):
    """Raised when the library is misconfigured (missing keys, bad values, etc.)."""


class StorageError(LatchedError):
    """Raised when a storage backend operation fails."""


class EmbeddingError(LatchedError):
    """Raised when an embedding provider operation fails."""


class ProviderError(LatchedError):
    """Raised when an LLM provider call fails."""


class PolicyError(LatchedError):
    """Raised when a cache policy constraint cannot be satisfied."""
