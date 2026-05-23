"""Core orchestration layer for latched.

This module will house the main ``Cache`` class that wires together an
embedding provider, a storage backend, and a cache policy.  No logic is
implemented yet; only the public interface is sketched here.
"""


class Cache:
    """Top-level entry point for latched semantic caching.

    Attributes:
        storage: The storage backend used to persist cache entries.
        embeddings: The embedding provider used to encode queries.
        policy: The eviction/admission policy governing cache behaviour.
    """
