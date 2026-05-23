"""Anthropic provider adapter.

Wraps the ``anthropic`` SDK to intercept Messages API calls and route them
through the latched caching layer.  The adapter is intentionally thin: it
delegates all actual API interaction to the upstream SDK.
"""
