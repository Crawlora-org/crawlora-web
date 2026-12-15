# Crawlora Web Retrieval Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `9`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| web | `web.capabilities` | `web-capabilities` | `GET /web/capabilities` | none | `ApiKeyAuth` | `WebCapabilitiesResponse` |  |
| web | `web.crawl` | `web-crawl` | `POST /web/crawl` | `request` (body ModelCrawlretrievalCrawlRequestDoc required) | `ApiKeyAuth` | `WebCrawlResponse` |  |
| web | `web.crawl_status` | `web-crawl-status` | `GET /web/crawl/{job_id}` | `job_id` (path String required) | `ApiKeyAuth` | `WebCrawlStatusResponse` |  |
| web | `web.crawl_cancel` | `web-crawl-cancel` | `POST /web/crawl/{job_id}/cancel` | `job_id` (path String required) | `ApiKeyAuth` | `WebCrawlCancelResponse` |  |
| web | `web.crawl_results` | `web-crawl-results` | `GET /web/crawl/{job_id}/results` | `job_id` (path String required)<br>`cursor` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `WebCrawlResultsResponse` |  |
| web | `web.map` | `web-map` | `POST /web/map` | `request` (body ModelRetrievalplatformMapRequest required) | `ApiKeyAuth` | `WebMapResponse` |  |
| web | `web.scrape` | `web-scrape` | `POST /web/scrape` | `scrapeOption` (body ModelWebScrapeOption required) | `ApiKeyAuth` | `WebScrapeResponse` |  |
| web | `web.search` | `web-search` | `POST /web/search` | `request` (body ModelRetrievalplatformWebSearchRequest required) | `ApiKeyAuth` | `WebSearchResponse` |  |
| web | `web.techstack` | `web-techstack` | `POST /web/techstack` | `request` (body ModelWebTechStackOption required) | `ApiKeyAuth` | `WebTechstackResponse` |  |
