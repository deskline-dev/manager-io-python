"""Deskline Manager.io SDK for Python.

Sync and async clients, zero runtime dependencies, Python 3.9 or
later. See the package README for examples.
"""

from .client import RESOURCES, DesklineManagerIoClient, BoundManagerIoConsumer, __version__
from .async_client import AsyncBoundManagerIoConsumer, AsyncDesklineManagerIoClient
from .errors import APIConnectionError, APIConnectionTimeoutError, DesklineError
from .webhooks import verify_webhook_signature

__all__ = [
    "RESOURCES",
    "AsyncBoundManagerIoConsumer",
    "AsyncDesklineManagerIoClient",
    "BoundManagerIoConsumer",
    "DesklineManagerIoClient",
    "APIConnectionError",
    "APIConnectionTimeoutError",
    "DesklineError",
    "__version__",
    "verify_webhook_signature",
]
