"""Abstract base class for LLM provider adapters.

A provider adapter wraps an LLM API (OpenAI, Anthropic, etc.) and exposes a
uniform interface so the caching layer can intercept calls without knowing
the specifics of the underlying SDK.
"""
