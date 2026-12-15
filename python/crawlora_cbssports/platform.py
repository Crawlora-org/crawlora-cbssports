"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class CBSSportsClient(CrawloraClient):
    """Synchronous CBS Sports API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-cbssports-python/0.1.0')
        super().__init__(*args, **kwargs)

    def article(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cbssports-article', params, response_type=response_type, timeout=timeout, headers=headers)

    def author(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cbssports-author', params, response_type=response_type, timeout=timeout, headers=headers)

    def headlines(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cbssports-headlines', params, response_type=response_type, timeout=timeout, headers=headers)

    def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cbssports-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def sections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cbssports-sections', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncCBSSportsClient(AsyncCrawloraClient):
    """Asynchronous CBS Sports API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-cbssports-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def article(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cbssports-article', params, response_type=response_type, timeout=timeout, headers=headers)

    async def author(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cbssports-author', params, response_type=response_type, timeout=timeout, headers=headers)

    async def headlines(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cbssports-headlines', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cbssports-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cbssports-sections', params, response_type=response_type, timeout=timeout, headers=headers)
