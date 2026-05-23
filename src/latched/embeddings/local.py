"""Local (on-device) embedding provider.

Generates embeddings using a locally loaded model (e.g. via ``sentence-
transformers``) without any network requests.  Suitable for air-gapped
environments or when minimising external API costs.
"""
