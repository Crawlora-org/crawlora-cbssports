"""Typed CBS Sports client for the Crawlora hosted API."""

from .platform import CBSSportsClient, AsyncCBSSportsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CBSSportsClient
AsyncClient = AsyncCBSSportsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'CBS Sports'
PLATFORM = 'cbssports'
CONTRACT_REVISION = 'sha256:49f62b51e0efe6cc2a2f8d4f7f57fce820cb2c9befa8c7868bc589a6ae6cb035'

__all__ = [
    "CBSSportsClient", "AsyncCBSSportsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
