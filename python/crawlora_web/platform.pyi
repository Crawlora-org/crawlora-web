from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelWebTechStackResponseDoc = TypedDict('ModelWebTechStackResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWebTechStackResult],
    'msg': NotRequired[str],
}, total=False)

ModelWebTechStackResult = TypedDict('ModelWebTechStackResult', {
    'categories': NotRequired[list[str]],
    'count': NotRequired[int],
    'detector_version': NotRequired[str],
    'failure_reason': NotRequired[str],
    'final_url': NotRequired[str],
    'is_infrastructure': NotRequired[bool],
    'reachable': NotRequired[bool],
    'technologies': NotRequired[list[ModelTechstackTechnology]],
    'unmatched_evidence': NotRequired[ModelTechstackUnmatchedEvidence],
    'url': NotRequired[str],
}, total=False)

ModelTechstackUnmatchedEvidence = TypedDict('ModelTechstackUnmatchedEvidence', {
    'domains': NotRequired[list[str]],
    'generator': NotRequired[str],
}, total=False)

ModelTechstackTechnology = TypedDict('ModelTechstackTechnology', {
    'categories': NotRequired[list[str]],
    'confidence': NotRequired[str],
    'evidence': NotRequired[str],
    'name': NotRequired[str],
    'version': NotRequired[str],
}, total=False)

ModelWebTechStackOption = TypedDict('ModelWebTechStackOption', {
    'render': NotRequired[Literal['browser', 'auto', 'http']],
    'url': Required[str],
}, total=False)

ModelRetrievalplatformWebSearchResponse = TypedDict('ModelRetrievalplatformWebSearchResponse', {
    'coverage': NotRequired[list[ModelRetrievaltypesSourceCoverage]],
    'items': NotRequired[list[ModelWebretrievalWebSearchHit]],
    'partial': NotRequired[bool],
    'usage': NotRequired[ModelRetrievaltypesUsage],
    'warnings': NotRequired[list[ModelRetrievaltypesWarning]],
}, total=False)

ModelRetrievaltypesWarning = TypedDict('ModelRetrievaltypesWarning', {
    'code': NotRequired[ModelRetrievaltypesWarningCode],
    'message': NotRequired[str],
    'source_id': NotRequired[str],
}, total=False)

ModelRetrievaltypesWarningCode = Literal['source_failed', 'source_not_indexed', 'discovery_truncated', 'ranking_window_limit', 'imprecise_date_excluded', 'content_unavailable', 'cached_source_stale']

ModelRetrievaltypesUsage = TypedDict('ModelRetrievaltypesUsage', {
    'browser_renders': NotRequired[int],
    'credits_charged': NotRequired[int],
    'credits_released': NotRequired[int],
    'credits_reserved': NotRequired[int],
    'fetch_attempts': NotRequired[int],
    'fetched_urls': NotRequired[int],
    'input_tokens': NotRequired[int],
    'output_tokens': NotRequired[int],
    'search_requests': NotRequired[int],
    'settlement_pending': NotRequired[bool],
}, total=False)

ModelWebretrievalWebSearchHit = TypedDict('ModelWebretrievalWebSearchHit', {
    'document': NotRequired[ModelRetrievaltypesDocument],
    'fetch_failure': NotRequired[ModelRetrievaltypesFailure],
    'provider': NotRequired[str],
    'rank': NotRequired[int],
    'retrieved_at': NotRequired[str],
    'snippet': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRetrievaltypesFailure = TypedDict('ModelRetrievaltypesFailure', {
    'message': NotRequired[str],
    'reason': NotRequired[ModelRetrievaltypesFailureReason],
    'retry_after_seconds': NotRequired[int],
    'retryable': NotRequired[bool],
}, total=False)

ModelRetrievaltypesFailureReason = Literal['invalid_url', 'unsupported_content_type', 'blocked', 'not_found', 'rate_limited', 'timeout', 'upstream_error', 'internal_error', 'out_of_scope', 'robots_disallowed', 'duplicate', 'limit_reached', 'unsupported_filter', 'unknown_source', 'idempotency_conflict', 'invalid_cursor', 'result_expired', 'full_text_unavailable', 'budget_exhausted']

ModelRetrievaltypesDocument = TypedDict('ModelRetrievaltypesDocument', {
    'content_sha256': NotRequired[str],
    'content_type': NotRequired[str],
    'document_id': NotRequired[str],
    'fetched_at': NotRequired[str],
    'final_url': NotRequired[str],
    'links': NotRequired[list[str]],
    'markdown': NotRequired[str],
    'metadata': NotRequired[ModelRetrievaltypesDocumentMetadata],
    'passages': NotRequired[list[ModelRetrievaltypesPassage]],
    'revision': NotRequired[str],
    'source_url': NotRequired[str],
    'truncated': NotRequired[bool],
}, total=False)

ModelRetrievaltypesPassage = TypedDict('ModelRetrievaltypesPassage', {
    'locator': NotRequired[ModelRetrievaltypesPassageLocator],
    'passage_id': NotRequired[str],
    'score': NotRequired[float],
    'text': NotRequired[str],
}, total=False)

ModelRetrievaltypesPassageLocator = TypedDict('ModelRetrievaltypesPassageLocator', {
    'anchor': NotRequired[str],
    'end_byte': NotRequired[int],
    'end_line': NotRequired[int],
    'heading': NotRequired[str],
    'page': NotRequired[int],
    'start_byte': NotRequired[int],
    'start_line': NotRequired[int],
}, total=False)

ModelRetrievaltypesDocumentMetadata = TypedDict('ModelRetrievaltypesDocumentMetadata', {
    'author': NotRequired[str],
    'description': NotRequired[str],
    'language': NotRequired[str],
    'modified_at': NotRequired[str],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelRetrievaltypesSourceCoverage = TypedDict('ModelRetrievaltypesSourceCoverage', {
    'corpus_revision': NotRequired[str],
    'failure': NotRequired[ModelRetrievaltypesFailure],
    'indexed_at': NotRequired[str],
    'retrieved_at': NotRequired[str],
    'source_id': NotRequired[str],
    'status': NotRequired[ModelRetrievaltypesCoverageStatus],
}, total=False)

ModelRetrievaltypesCoverageStatus = Literal['ok', 'failed', 'not_indexed', 'unsupported']

ModelRetrievalplatformWebSearchRequest = TypedDict('ModelRetrievalplatformWebSearchRequest', {
    'country': NotRequired[Literal['all', 'ar', 'at', 'au', 'be', 'br', 'ca', 'ch', 'cl', 'cn', 'de', 'dk', 'es', 'fi', 'fr', 'gb', 'gr', 'hk', 'id', 'in', 'it', 'jp', 'kr', 'mx', 'my', 'nl', 'no', 'nz', 'ph', 'pl', 'pt', 'ru', 'sa', 'se', 'sg', 'tr', 'tw', 'us', 'za']],
    'exclude_domains': NotRequired[list[str]],
    'include_domains': NotRequired[list[str]],
    'language': NotRequired[Literal['de-de', 'en-ca', 'en-gb', 'en-in', 'en-us', 'fi-fi', 'fr-ca', 'fr-fr', 'ja-jp', 'pt-br', 'sq-al', 'sw-ke', 'zh-tw']],
    'limit': NotRequired[int],
    'max_credits': NotRequired[int],
    'q': Required[str],
    'scrape': NotRequired[ModelRetrievaltypesFetchOptions],
    'scrape_limit': NotRequired[int],
}, total=False)

ModelRetrievaltypesFetchOptions = TypedDict('ModelRetrievaltypesFetchOptions', {
    'max_age': NotRequired[int],
    'only_main_content': NotRequired[bool],
    'render': NotRequired[ModelRetrievaltypesRenderMode],
    'wait_for': NotRequired[int],
}, total=False)

ModelRetrievaltypesRenderMode = Literal['auto', 'http', 'browser']

ModelWebBillingRejectionResponseDoc = TypedDict('ModelWebBillingRejectionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWebBillingRejectionDoc],
    'msg': NotRequired[str],
}, total=False)

ModelWebBillingRejectionDoc = TypedDict('ModelWebBillingRejectionDoc', {
    'credit_cost': NotRequired[int],
    'credits_included': NotRequired[int],
    'credits_remaining': NotRequired[int],
    'credits_used': NotRequired[int],
    'daily_credit_limit': NotRequired[int],
    'daily_credits_remaining': NotRequired[int],
    'daily_credits_used': NotRequired[int],
    'message': NotRequired[str],
    'payment_url': NotRequired[str],
    'plan': NotRequired[str],
    'rate_limit_per_minute': NotRequired[int],
    'reason': NotRequired[Literal['insufficient_credits', 'daily_credit_limit', 'payment_past_due', 'rate_limited', 'ip_rate_limited']],
    'reset_scope': NotRequired[Literal['daily', 'monthly', 'minute', 'ip_window', 'payment']],
    'resets_at': NotRequired[str],
    'retry_after_seconds': NotRequired[int],
    'suggested_plan': NotRequired[str],
    'upgrade_url': NotRequired[str],
}, total=False)

ModelWebScrapeResponseDoc = TypedDict('ModelWebScrapeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWebScrapeResult],
    'msg': NotRequired[str],
}, total=False)

ModelWebScrapeResult = TypedDict('ModelWebScrapeResult', {
    'html': NotRequired[str],
    'link_details': NotRequired[list[ModelWebScrapeLink]],
    'links': NotRequired[list[str]],
    'markdown': NotRequired[str],
    'metadata': NotRequired[ModelWebScrapeMetadata],
    'raw_html': NotRequired[str],
    'scrape': NotRequired[ModelWebScrapeInfo],
}, total=False)

ModelWebScrapeInfo = TypedDict('ModelWebScrapeInfo', {
    'backend': NotRequired[str],
    'cache_state': NotRequired[str],
    'cached_at': NotRequired[str],
    'escalated': NotRequired[bool],
    'method': NotRequired[str],
    'render_failed': NotRequired[bool],
}, total=False)

ModelWebScrapeMetadata = TypedDict('ModelWebScrapeMetadata', {
    'author': NotRequired[str],
    'canonical_url': NotRequired[str],
    'content_type': NotRequired[str],
    'description': NotRequired[str],
    'final_url': NotRequired[str],
    'image': NotRequired[str],
    'language': NotRequired[str],
    'modified_at': NotRequired[str],
    'published_at': NotRequired[str],
    'section': NotRequired[str],
    'site_name': NotRequired[str],
    'source_url': NotRequired[str],
    'status_code': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

ModelWebScrapeLink = TypedDict('ModelWebScrapeLink', {
    'href': NotRequired[str],
    'rel': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelWebScrapeOption = TypedDict('ModelWebScrapeOption', {
    'backend': NotRequired[str],
    'dedicated': NotRequired[bool],
    'formats': NotRequired[list[str]],
    'max_age': NotRequired[int],
    'only_main_content': NotRequired[bool],
    'proxy': NotRequired[str],
    'render': NotRequired[Literal['auto', 'http', 'browser', 'unblocker']],
    'store_in_cache': NotRequired[bool],
    'url': Required[str],
    'wait_for': NotRequired[int],
}, total=False)

ModelRetrievalplatformMapResponse = TypedDict('ModelRetrievalplatformMapResponse', {
    'coverage': NotRequired[str],
    'expires_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelWebretrievalDiscoveredUrl]],
    'next_cursor': NotRequired[str],
    'partial': NotRequired[bool],
    'truncated': NotRequired[bool],
    'usage': NotRequired[ModelRetrievaltypesUsage],
    'warnings': NotRequired[list[ModelRetrievaltypesWarning]],
}, total=False)

ModelWebretrievalDiscoveredUrl = TypedDict('ModelWebretrievalDiscoveredUrl', {
    'discovered_via': NotRequired[str],
    'last_modified': NotRequired[str],
    'observed_at': NotRequired[str],
    'parent_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRetrievalplatformMapRequest = TypedDict('ModelRetrievalplatformMapRequest', {
    'cursor': NotRequired[str],
    'max_urls': NotRequired[int],
    'page_size': NotRequired[int],
    'scope': NotRequired[ModelRetrievaltypesUrlscope],
    'sitemap': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelRetrievaltypesUrlscope = TypedDict('ModelRetrievaltypesUrlscope', {
    'exclude_paths': NotRequired[list[str]],
    'include_paths': NotRequired[list[str]],
    'include_subdomains': NotRequired[bool],
    'query_policy': NotRequired[ModelRetrievaltypesQueryPolicy],
}, total=False)

ModelRetrievaltypesQueryPolicy = Literal['preserve', 'drop_tracking']

ModelCrawlretrievalCrawlResultsEnvelope = TypedDict('ModelCrawlretrievalCrawlResultsEnvelope', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrawlretrievalCrawlResultsDoc],
    'msg': NotRequired[str],
}, total=False)

ModelCrawlretrievalCrawlResultsDoc = TypedDict('ModelCrawlretrievalCrawlResultsDoc', {
    'expires_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelCrawlretrievalCrawlOutcomeDoc]],
    'job_id': NotRequired[str],
    'next_cursor': NotRequired[str],
    'partial': NotRequired[bool],
    'progress': NotRequired[ModelRetrievaltypesJobProgress],
    'snapshot_sequence': NotRequired[int],
    'state': NotRequired[Literal['queued', 'running', 'cancelling', 'succeeded', 'failed', 'cancelled']],
    'usage': NotRequired[ModelRetrievaltypesUsage],
}, total=False)

ModelRetrievaltypesJobProgress = TypedDict('ModelRetrievaltypesJobProgress', {
    'admitted': NotRequired[int],
    'discovered': NotRequired[int],
    'discovery_excluded': NotRequired[int],
    'failed': NotRequired[int],
    'in_flight': NotRequired[int],
    'queued': NotRequired[int],
    'skipped': NotRequired[int],
    'succeeded': NotRequired[int],
}, total=False)

ModelCrawlretrievalCrawlOutcomeDoc = TypedDict('ModelCrawlretrievalCrawlOutcomeDoc', {
    'depth': NotRequired[int],
    'document': NotRequired[ModelRetrievaltypesDocument],
    'failure': NotRequired[ModelCrawlretrievalCrawlFailureDoc],
    'outcome': NotRequired[Literal['succeeded', 'failed', 'skipped']],
    'sequence': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelCrawlretrievalCrawlFailureDoc = TypedDict('ModelCrawlretrievalCrawlFailureDoc', {
    'message': NotRequired[str],
    'reason': NotRequired[Literal['invalid_url', 'unsupported_content_type', 'blocked', 'not_found', 'rate_limited', 'timeout', 'upstream_error', 'internal_error', 'out_of_scope', 'robots_disallowed', 'duplicate', 'limit_reached', 'unsupported_filter', 'unknown_source', 'idempotency_conflict', 'invalid_cursor', 'result_expired', 'full_text_unavailable', 'budget_exhausted']],
    'retry_after_seconds': NotRequired[int],
    'retryable': NotRequired[bool],
}, total=False)

ModelCrawlretrievalCrawlStatusEnvelope = TypedDict('ModelCrawlretrievalCrawlStatusEnvelope', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrawlretrievalCrawlJobStatusDoc],
    'msg': NotRequired[str],
}, total=False)

ModelCrawlretrievalCrawlJobStatusDoc = TypedDict('ModelCrawlretrievalCrawlJobStatusDoc', {
    'cancel_requested': NotRequired[bool],
    'completion_reason': NotRequired[Literal['frontier_exhausted', 'completed', 'page_limit', 'round_limit', 'deadline', 'budget', 'cancelled', 'upstream_failure', 'internal_failure']],
    'created_at': NotRequired[str],
    'deadline_at': NotRequired[str],
    'error': NotRequired[ModelCrawlretrievalCrawlFailureDoc],
    'expires_at': NotRequired[str],
    'job_id': NotRequired[str],
    'kind': NotRequired[Literal['crawl']],
    'partial': NotRequired[bool],
    'progress': NotRequired[ModelRetrievaltypesJobProgress],
    'state': NotRequired[Literal['queued', 'running', 'cancelling', 'succeeded', 'failed', 'cancelled']],
    'updated_at': NotRequired[str],
    'usage': NotRequired[ModelRetrievaltypesUsage],
    'warnings': NotRequired[list[ModelCrawlretrievalCrawlWarningDoc]],
}, total=False)

ModelCrawlretrievalCrawlWarningDoc = TypedDict('ModelCrawlretrievalCrawlWarningDoc', {
    'code': NotRequired[Literal['source_failed', 'source_not_indexed', 'discovery_truncated', 'ranking_window_limit', 'imprecise_date_excluded', 'content_unavailable', 'cached_source_stale']],
    'message': NotRequired[str],
    'source_id': NotRequired[str],
}, total=False)

ModelCrawlretrievalCrawlSubmissionEnvelope = TypedDict('ModelCrawlretrievalCrawlSubmissionEnvelope', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCrawlretrievalCrawlJobSubmissionDoc],
    'msg': NotRequired[str],
}, total=False)

ModelCrawlretrievalCrawlJobSubmissionDoc = TypedDict('ModelCrawlretrievalCrawlJobSubmissionDoc', {
    'deadline_at': NotRequired[str],
    'job_id': NotRequired[str],
    'replayed': NotRequired[bool],
    'results_url': NotRequired[str],
    'state': NotRequired[Literal['queued', 'running', 'cancelling', 'succeeded', 'failed', 'cancelled']],
    'status_url': NotRequired[str],
}, total=False)

ModelCrawlretrievalCrawlRequestDoc = TypedDict('ModelCrawlretrievalCrawlRequestDoc', {
    'fetch': NotRequired[ModelCrawlretrievalCrawlFetchDoc],
    'idempotency_key': Required[str],
    'limits': Required[ModelCrawlretrievalCrawlLimitsDoc],
    'scope': NotRequired[ModelCrawlretrievalCrawlScopeDoc],
    'sitemap': NotRequired[Literal['include', 'only', 'skip']],
    'url': Required[str],
}, total=False)

ModelCrawlretrievalCrawlScopeDoc = TypedDict('ModelCrawlretrievalCrawlScopeDoc', {
    'exclude_paths': NotRequired[list[str]],
    'include_paths': NotRequired[list[str]],
    'include_subdomains': NotRequired[bool],
    'query_policy': NotRequired[Literal['preserve', 'drop_tracking']],
}, total=False)

ModelCrawlretrievalCrawlLimitsDoc = TypedDict('ModelCrawlretrievalCrawlLimitsDoc', {
    'max_browser_renders': NotRequired[int],
    'max_credits': Required[int],
    'max_depth': NotRequired[int],
    'max_pages': NotRequired[int],
    'max_total_bytes': NotRequired[int],
    'timeout_seconds': NotRequired[int],
}, total=False)

ModelCrawlretrievalCrawlFetchDoc = TypedDict('ModelCrawlretrievalCrawlFetchDoc', {
    'max_age': NotRequired[int],
    'only_main_content': NotRequired[bool],
    'render': NotRequired[Literal['auto', 'http']],
    'wait_for': NotRequired[int],
}, total=False)

ModelRetrievalplatformCapabilitiesResponse = TypedDict('ModelRetrievalplatformCapabilitiesResponse', {
    'available_operations': NotRequired[list[str]],
    'billing_bypassed': NotRequired[bool],
    'contract_version': NotRequired[str],
    'crawl_available': NotRequired[bool],
    'crawl_max_pages': NotRequired[int],
    'map_max_urls': NotRequired[int],
    'max_active_jobs': NotRequired[int],
    'max_job_credits': NotRequired[int],
    'model_rates': NotRequired[dict[str, ModelRetrievalpricingModelRates]],
    'pricing': NotRequired[ModelRetrievalplatformUnitPrices],
    'query_policies': NotRequired[list[str]],
    'render_modes': NotRequired[list[str]],
    'research_available': NotRequired[bool],
    'search_max_results': NotRequired[int],
    'sitemap_modes': NotRequired[list[str]],
}, total=False)

ModelRetrievalplatformUnitPrices = TypedDict('ModelRetrievalplatformUnitPrices', {
    'browser_document_credits': NotRequired[int],
    'cached_read_credits': NotRequired[int],
    'citation_seed_credits': NotRequired[int],
    'control_request_credits': NotRequired[int],
    'currency': NotRequired[str],
    'http_document_credits': NotRequired[int],
    'job_submission_credits': NotRequired[int],
    'map_base_credits': NotRequired[int],
    'map_resource_credits': NotRequired[int],
    'paper_full_text_credits': NotRequired[int],
    'paper_metadata_credits': NotRequired[int],
    'paper_search_query_credits': NotRequired[int],
    'search_request_credits': NotRequired[int],
}, total=False)

ModelRetrievalpricingModelRates = TypedDict('ModelRetrievalpricingModelRates', {
    'cached_input_credits_per_million': NotRequired[int],
    'input_credits_per_million': NotRequired[int],
    'output_credits_per_million': NotRequired[int],
}, total=False)

WebCapabilitiesResponse = Any
WebCapabilitiesParams = TypedDict('WebCapabilitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

WebCrawlBody = ModelCrawlretrievalCrawlRequestDoc
WebCrawlResponse = Any
WebCrawlParams = TypedDict('WebCrawlParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'request': Required[WebCrawlBody],
}, total=False)

WebCrawlStatusResponse = ModelCrawlretrievalCrawlStatusEnvelope
WebCrawlStatusParams = TypedDict('WebCrawlStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'job_id': Required[str],
}, total=False)

WebCrawlCancelResponse = ModelCrawlretrievalCrawlStatusEnvelope
WebCrawlCancelParams = TypedDict('WebCrawlCancelParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'job_id': Required[str],
}, total=False)

WebCrawlResultsResponse = ModelCrawlretrievalCrawlResultsEnvelope
WebCrawlResultsParams = TypedDict('WebCrawlResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'job_id': Required[str],
    'cursor': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

WebMapBody = ModelRetrievalplatformMapRequest
WebMapResponse = Any
WebMapParams = TypedDict('WebMapParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'request': Required[WebMapBody],
}, total=False)

WebScrapeBody = ModelWebScrapeOption
WebScrapeResponse = ModelWebScrapeResponseDoc
WebScrapeParams = TypedDict('WebScrapeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'scrapeOption': Required[WebScrapeBody],
}, total=False)

WebSearchBody = ModelRetrievalplatformWebSearchRequest
WebSearchResponse = Any
WebSearchParams = TypedDict('WebSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'request': Required[WebSearchBody],
}, total=False)

WebTechstackBody = ModelWebTechStackOption
WebTechstackResponse = ModelWebTechStackResponseDoc
WebTechstackParams = TypedDict('WebTechstackParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'request': Required[WebTechstackBody],
}, total=False)

class WebGroup:
    @overload
    def capabilities(self, **params: Unpack[WebCapabilitiesStreamParams]) -> BinaryIO: ...
    @overload
    def capabilities(self, **params: Unpack[WebCapabilitiesTextResponseParams]) -> str: ...
    @overload
    def capabilities(self, **params: Unpack[WebCapabilitiesDefaultParams]) -> WebCapabilitiesResponse: ...
    @overload
    def crawl(self, **params: Unpack[WebCrawlStreamParams]) -> BinaryIO: ...
    @overload
    def crawl(self, **params: Unpack[WebCrawlTextResponseParams]) -> str: ...
    @overload
    def crawl(self, **params: Unpack[WebCrawlDefaultParams]) -> WebCrawlResponse: ...
    @overload
    def crawl_status(self, **params: Unpack[WebCrawlStatusStreamParams]) -> BinaryIO: ...
    @overload
    def crawl_status(self, **params: Unpack[WebCrawlStatusTextResponseParams]) -> str: ...
    @overload
    def crawl_status(self, **params: Unpack[WebCrawlStatusDefaultParams]) -> WebCrawlStatusResponse: ...
    @overload
    def crawl_cancel(self, **params: Unpack[WebCrawlCancelStreamParams]) -> BinaryIO: ...
    @overload
    def crawl_cancel(self, **params: Unpack[WebCrawlCancelTextResponseParams]) -> str: ...
    @overload
    def crawl_cancel(self, **params: Unpack[WebCrawlCancelDefaultParams]) -> WebCrawlCancelResponse: ...
    @overload
    def crawl_results(self, **params: Unpack[WebCrawlResultsStreamParams]) -> BinaryIO: ...
    @overload
    def crawl_results(self, **params: Unpack[WebCrawlResultsTextResponseParams]) -> str: ...
    @overload
    def crawl_results(self, **params: Unpack[WebCrawlResultsDefaultParams]) -> WebCrawlResultsResponse: ...
    @overload
    def map(self, **params: Unpack[WebMapStreamParams]) -> BinaryIO: ...
    @overload
    def map(self, **params: Unpack[WebMapTextResponseParams]) -> str: ...
    @overload
    def map(self, **params: Unpack[WebMapDefaultParams]) -> WebMapResponse: ...
    @overload
    def scrape(self, **params: Unpack[WebScrapeStreamParams]) -> BinaryIO: ...
    @overload
    def scrape(self, **params: Unpack[WebScrapeTextResponseParams]) -> str: ...
    @overload
    def scrape(self, **params: Unpack[WebScrapeDefaultParams]) -> WebScrapeResponse: ...
    @overload
    def search(self, **params: Unpack[WebSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[WebSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[WebSearchDefaultParams]) -> WebSearchResponse: ...
    @overload
    def techstack(self, **params: Unpack[WebTechstackStreamParams]) -> BinaryIO: ...
    @overload
    def techstack(self, **params: Unpack[WebTechstackTextResponseParams]) -> str: ...
    @overload
    def techstack(self, **params: Unpack[WebTechstackDefaultParams]) -> WebTechstackResponse: ...

OperationId = Literal[
    'web-capabilities',
    'web-crawl',
    'web-crawl-status',
    'web-crawl-cancel',
    'web-crawl-results',
    'web-map',
    'web-scrape',
    'web-search',
    'web-techstack',
]

class CrawloraClient:
    web: WebGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-capabilities'],
        params: WebCapabilitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCapabilitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-crawl'],
        params: WebCrawlParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCrawlResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-crawl-status'],
        params: WebCrawlStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCrawlStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-crawl-cancel'],
        params: WebCrawlCancelParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCrawlCancelResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-crawl-results'],
        params: WebCrawlResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCrawlResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-map'],
        params: WebMapParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebMapResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-scrape'],
        params: WebScrapeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebScrapeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-search'],
        params: WebSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['web-techstack'],
        params: WebTechstackParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebTechstackResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-capabilities'],
        params: WebCapabilitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCapabilitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-crawl'],
        params: WebCrawlParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCrawlResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-crawl-status'],
        params: WebCrawlStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCrawlStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-crawl-cancel'],
        params: WebCrawlCancelParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCrawlCancelResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-crawl-results'],
        params: WebCrawlResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebCrawlResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-map'],
        params: WebMapParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebMapResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-scrape'],
        params: WebScrapeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebScrapeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-search'],
        params: WebSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['web-techstack'],
        params: WebTechstackParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WebTechstackResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class WebClient(CrawloraClient):
    def __enter__(self) -> WebClient: ...
    @overload
    def capabilities(self, **params: Unpack[WebCapabilitiesStreamParams]) -> BinaryIO: ...
    @overload
    def capabilities(self, **params: Unpack[WebCapabilitiesTextResponseParams]) -> str: ...
    @overload
    def capabilities(self, **params: Unpack[WebCapabilitiesDefaultParams]) -> WebCapabilitiesResponse: ...
    @overload
    def crawl(self, **params: Unpack[WebCrawlStreamParams]) -> BinaryIO: ...
    @overload
    def crawl(self, **params: Unpack[WebCrawlTextResponseParams]) -> str: ...
    @overload
    def crawl(self, **params: Unpack[WebCrawlDefaultParams]) -> WebCrawlResponse: ...
    @overload
    def crawl_status(self, **params: Unpack[WebCrawlStatusStreamParams]) -> BinaryIO: ...
    @overload
    def crawl_status(self, **params: Unpack[WebCrawlStatusTextResponseParams]) -> str: ...
    @overload
    def crawl_status(self, **params: Unpack[WebCrawlStatusDefaultParams]) -> WebCrawlStatusResponse: ...
    @overload
    def crawl_cancel(self, **params: Unpack[WebCrawlCancelStreamParams]) -> BinaryIO: ...
    @overload
    def crawl_cancel(self, **params: Unpack[WebCrawlCancelTextResponseParams]) -> str: ...
    @overload
    def crawl_cancel(self, **params: Unpack[WebCrawlCancelDefaultParams]) -> WebCrawlCancelResponse: ...
    @overload
    def crawl_results(self, **params: Unpack[WebCrawlResultsStreamParams]) -> BinaryIO: ...
    @overload
    def crawl_results(self, **params: Unpack[WebCrawlResultsTextResponseParams]) -> str: ...
    @overload
    def crawl_results(self, **params: Unpack[WebCrawlResultsDefaultParams]) -> WebCrawlResultsResponse: ...
    @overload
    def map(self, **params: Unpack[WebMapStreamParams]) -> BinaryIO: ...
    @overload
    def map(self, **params: Unpack[WebMapTextResponseParams]) -> str: ...
    @overload
    def map(self, **params: Unpack[WebMapDefaultParams]) -> WebMapResponse: ...
    @overload
    def scrape(self, **params: Unpack[WebScrapeStreamParams]) -> BinaryIO: ...
    @overload
    def scrape(self, **params: Unpack[WebScrapeTextResponseParams]) -> str: ...
    @overload
    def scrape(self, **params: Unpack[WebScrapeDefaultParams]) -> WebScrapeResponse: ...
    @overload
    def search(self, **params: Unpack[WebSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[WebSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[WebSearchDefaultParams]) -> WebSearchResponse: ...
    @overload
    def techstack(self, **params: Unpack[WebTechstackStreamParams]) -> BinaryIO: ...
    @overload
    def techstack(self, **params: Unpack[WebTechstackTextResponseParams]) -> str: ...
    @overload
    def techstack(self, **params: Unpack[WebTechstackDefaultParams]) -> WebTechstackResponse: ...

class AsyncWebClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncWebClient: ...
    web: _AsyncWebGroup
    @overload
    async def capabilities(self, **params: Unpack[WebCapabilitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def capabilities(self, **params: Unpack[WebCapabilitiesTextResponseParams]) -> str: ...
    @overload
    async def capabilities(self, **params: Unpack[WebCapabilitiesDefaultParams]) -> WebCapabilitiesResponse: ...
    @overload
    async def crawl(self, **params: Unpack[WebCrawlStreamParams]) -> BinaryIO: ...
    @overload
    async def crawl(self, **params: Unpack[WebCrawlTextResponseParams]) -> str: ...
    @overload
    async def crawl(self, **params: Unpack[WebCrawlDefaultParams]) -> WebCrawlResponse: ...
    @overload
    async def crawl_status(self, **params: Unpack[WebCrawlStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def crawl_status(self, **params: Unpack[WebCrawlStatusTextResponseParams]) -> str: ...
    @overload
    async def crawl_status(self, **params: Unpack[WebCrawlStatusDefaultParams]) -> WebCrawlStatusResponse: ...
    @overload
    async def crawl_cancel(self, **params: Unpack[WebCrawlCancelStreamParams]) -> BinaryIO: ...
    @overload
    async def crawl_cancel(self, **params: Unpack[WebCrawlCancelTextResponseParams]) -> str: ...
    @overload
    async def crawl_cancel(self, **params: Unpack[WebCrawlCancelDefaultParams]) -> WebCrawlCancelResponse: ...
    @overload
    async def crawl_results(self, **params: Unpack[WebCrawlResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def crawl_results(self, **params: Unpack[WebCrawlResultsTextResponseParams]) -> str: ...
    @overload
    async def crawl_results(self, **params: Unpack[WebCrawlResultsDefaultParams]) -> WebCrawlResultsResponse: ...
    @overload
    async def map(self, **params: Unpack[WebMapStreamParams]) -> BinaryIO: ...
    @overload
    async def map(self, **params: Unpack[WebMapTextResponseParams]) -> str: ...
    @overload
    async def map(self, **params: Unpack[WebMapDefaultParams]) -> WebMapResponse: ...
    @overload
    async def scrape(self, **params: Unpack[WebScrapeStreamParams]) -> BinaryIO: ...
    @overload
    async def scrape(self, **params: Unpack[WebScrapeTextResponseParams]) -> str: ...
    @overload
    async def scrape(self, **params: Unpack[WebScrapeDefaultParams]) -> WebScrapeResponse: ...
    @overload
    async def search(self, **params: Unpack[WebSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[WebSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[WebSearchDefaultParams]) -> WebSearchResponse: ...
    @overload
    async def techstack(self, **params: Unpack[WebTechstackStreamParams]) -> BinaryIO: ...
    @overload
    async def techstack(self, **params: Unpack[WebTechstackTextResponseParams]) -> str: ...
    @overload
    async def techstack(self, **params: Unpack[WebTechstackDefaultParams]) -> WebTechstackResponse: ...

class _AsyncWebGroup:
    @overload
    async def capabilities(self, **params: Unpack[WebCapabilitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def capabilities(self, **params: Unpack[WebCapabilitiesTextResponseParams]) -> str: ...
    @overload
    async def capabilities(self, **params: Unpack[WebCapabilitiesDefaultParams]) -> WebCapabilitiesResponse: ...
    @overload
    async def crawl(self, **params: Unpack[WebCrawlStreamParams]) -> BinaryIO: ...
    @overload
    async def crawl(self, **params: Unpack[WebCrawlTextResponseParams]) -> str: ...
    @overload
    async def crawl(self, **params: Unpack[WebCrawlDefaultParams]) -> WebCrawlResponse: ...
    @overload
    async def crawl_status(self, **params: Unpack[WebCrawlStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def crawl_status(self, **params: Unpack[WebCrawlStatusTextResponseParams]) -> str: ...
    @overload
    async def crawl_status(self, **params: Unpack[WebCrawlStatusDefaultParams]) -> WebCrawlStatusResponse: ...
    @overload
    async def crawl_cancel(self, **params: Unpack[WebCrawlCancelStreamParams]) -> BinaryIO: ...
    @overload
    async def crawl_cancel(self, **params: Unpack[WebCrawlCancelTextResponseParams]) -> str: ...
    @overload
    async def crawl_cancel(self, **params: Unpack[WebCrawlCancelDefaultParams]) -> WebCrawlCancelResponse: ...
    @overload
    async def crawl_results(self, **params: Unpack[WebCrawlResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def crawl_results(self, **params: Unpack[WebCrawlResultsTextResponseParams]) -> str: ...
    @overload
    async def crawl_results(self, **params: Unpack[WebCrawlResultsDefaultParams]) -> WebCrawlResultsResponse: ...
    @overload
    async def map(self, **params: Unpack[WebMapStreamParams]) -> BinaryIO: ...
    @overload
    async def map(self, **params: Unpack[WebMapTextResponseParams]) -> str: ...
    @overload
    async def map(self, **params: Unpack[WebMapDefaultParams]) -> WebMapResponse: ...
    @overload
    async def scrape(self, **params: Unpack[WebScrapeStreamParams]) -> BinaryIO: ...
    @overload
    async def scrape(self, **params: Unpack[WebScrapeTextResponseParams]) -> str: ...
    @overload
    async def scrape(self, **params: Unpack[WebScrapeDefaultParams]) -> WebScrapeResponse: ...
    @overload
    async def search(self, **params: Unpack[WebSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[WebSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[WebSearchDefaultParams]) -> WebSearchResponse: ...
    @overload
    async def techstack(self, **params: Unpack[WebTechstackStreamParams]) -> BinaryIO: ...
    @overload
    async def techstack(self, **params: Unpack[WebTechstackTextResponseParams]) -> str: ...
    @overload
    async def techstack(self, **params: Unpack[WebTechstackDefaultParams]) -> WebTechstackResponse: ...

WebCapabilitiesDefaultParams = TypedDict('WebCapabilitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

WebCapabilitiesTextResponseParams = TypedDict('WebCapabilitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

WebCapabilitiesStreamParams = TypedDict('WebCapabilitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

WebCrawlDefaultParams = TypedDict('WebCrawlDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'request': Required[WebCrawlBody],
}, total=False)

WebCrawlTextResponseParams = TypedDict('WebCrawlTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'request': Required[WebCrawlBody],
}, total=False)

WebCrawlStreamParams = TypedDict('WebCrawlStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'request': Required[WebCrawlBody],
}, total=False)

WebCrawlStatusDefaultParams = TypedDict('WebCrawlStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'job_id': Required[str],
}, total=False)

WebCrawlStatusTextResponseParams = TypedDict('WebCrawlStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'job_id': Required[str],
}, total=False)

WebCrawlStatusStreamParams = TypedDict('WebCrawlStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'job_id': Required[str],
}, total=False)

WebCrawlCancelDefaultParams = TypedDict('WebCrawlCancelDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'job_id': Required[str],
}, total=False)

WebCrawlCancelTextResponseParams = TypedDict('WebCrawlCancelTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'job_id': Required[str],
}, total=False)

WebCrawlCancelStreamParams = TypedDict('WebCrawlCancelStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'job_id': Required[str],
}, total=False)

WebCrawlResultsDefaultParams = TypedDict('WebCrawlResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'job_id': Required[str],
    'cursor': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

WebCrawlResultsTextResponseParams = TypedDict('WebCrawlResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'job_id': Required[str],
    'cursor': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

WebCrawlResultsStreamParams = TypedDict('WebCrawlResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'job_id': Required[str],
    'cursor': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

WebMapDefaultParams = TypedDict('WebMapDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'request': Required[WebMapBody],
}, total=False)

WebMapTextResponseParams = TypedDict('WebMapTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'request': Required[WebMapBody],
}, total=False)

WebMapStreamParams = TypedDict('WebMapStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'request': Required[WebMapBody],
}, total=False)

WebScrapeDefaultParams = TypedDict('WebScrapeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'scrapeOption': Required[WebScrapeBody],
}, total=False)

WebScrapeTextResponseParams = TypedDict('WebScrapeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'scrapeOption': Required[WebScrapeBody],
}, total=False)

WebScrapeStreamParams = TypedDict('WebScrapeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'scrapeOption': Required[WebScrapeBody],
}, total=False)

WebSearchDefaultParams = TypedDict('WebSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'request': Required[WebSearchBody],
}, total=False)

WebSearchTextResponseParams = TypedDict('WebSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'request': Required[WebSearchBody],
}, total=False)

WebSearchStreamParams = TypedDict('WebSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'request': Required[WebSearchBody],
}, total=False)

WebTechstackDefaultParams = TypedDict('WebTechstackDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'request': Required[WebTechstackBody],
}, total=False)

WebTechstackTextResponseParams = TypedDict('WebTechstackTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'request': Required[WebTechstackBody],
}, total=False)

WebTechstackStreamParams = TypedDict('WebTechstackStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'request': Required[WebTechstackBody],
}, total=False)
