"""Redis storage backend.

Persists cache entries in Redis using the ``redis-py`` async client.
Supports TTL-based expiry natively via Redis ``EXPIRE`` commands.  Requires
an external Redis server; connection parameters are supplied at construction
time.
"""
