"""In-process memory storage backend.

Stores cache entries in a plain Python dict.  Suitable for testing and for
short-lived processes where cross-process persistence is not required.  All
data is lost when the process exits.
"""
