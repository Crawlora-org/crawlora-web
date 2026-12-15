"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class WebClient(CrawloraClient):
    """Synchronous Web Retrieval API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-web-python/0.1.0')
        super().__init__(*args, **kwargs)

    def capabilities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-capabilities', params, response_type=response_type, timeout=timeout, headers=headers)

    def crawl(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-crawl', params, response_type=response_type, timeout=timeout, headers=headers)

    def crawl_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-crawl-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def crawl_cancel(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-crawl-cancel', params, response_type=response_type, timeout=timeout, headers=headers)

    def crawl_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-crawl-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def map(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-map', params, response_type=response_type, timeout=timeout, headers=headers)

    def scrape(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-scrape', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def techstack(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('web-techstack', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncWebClient(AsyncCrawloraClient):
    """Asynchronous Web Retrieval API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-web-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def capabilities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-capabilities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crawl(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-crawl', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crawl_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-crawl-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crawl_cancel(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-crawl-cancel', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crawl_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-crawl-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def map(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-map', params, response_type=response_type, timeout=timeout, headers=headers)

    async def scrape(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-scrape', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def techstack(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('web-techstack', params, response_type=response_type, timeout=timeout, headers=headers)
