"""Typed Web Retrieval client for the Crawlora hosted API."""

from .platform import WebClient, AsyncWebClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = WebClient
AsyncClient = AsyncWebClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Web Retrieval'
PLATFORM = 'web'
CONTRACT_REVISION = 'sha256:0925c19208ddb259be15324b0a766d2846650b68ee11dc2c5837b13e20d2cf1d'

__all__ = [
    "WebClient", "AsyncWebClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]

from .workflows import wait_for_crawl as wait_for_crawl, crawl_and_wait as crawl_and_wait, scrape_batch as scrape_batch
__all__ += ['wait_for_crawl', 'crawl_and_wait', 'scrape_batch']
