"""Cache admission and eviction policies.

Policies determine whether a given query should be served from cache and
when existing entries should be evicted.  All policies will share a common
abstract interface defined here.
"""
