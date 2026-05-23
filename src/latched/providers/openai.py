"""OpenAI provider adapter.

Wraps the ``openai`` SDK to intercept chat completion calls and route them
through the latched caching layer.  The adapter is intentionally thin: it
delegates all actual API interaction to the upstream SDK.
"""
