"""Abstract base class for latched storage backends.

A storage backend is responsible for persisting and retrieving cache entries
(embeddings + raw responses) by key.  Implementations must be safe for
concurrent async access.
"""
