# Crawlora Web Retrieval JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `9`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| web | `web.capabilities` | `web-capabilities` | `GET /web/capabilities` | none | `ApiKeyAuth` | `WebCapabilitiesResponse` |  |
| web | `web.crawl` | `web-crawl` | `POST /web/crawl` | `request` (body string required) | `ApiKeyAuth` | `WebCrawlResponse` |  |
| web | `web.crawlStatus` | `web-crawl-status` | `GET /web/crawl/{job_id}` | `job_id` (path string required) | `ApiKeyAuth` | `WebCrawlStatusResponse` |  |
| web | `web.crawlCancel` | `web-crawl-cancel` | `POST /web/crawl/{job_id}/cancel` | `job_id` (path string required) | `ApiKeyAuth` | `WebCrawlCancelResponse` |  |
| web | `web.crawlResults` | `web-crawl-results` | `GET /web/crawl/{job_id}/results` | `job_id` (path string required)<br>`cursor` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `WebCrawlResultsResponse` |  |
| web | `web.map` | `web-map` | `POST /web/map` | `request` (body string required) | `ApiKeyAuth` | `WebMapResponse` |  |
| web | `web.scrape` | `web-scrape` | `POST /web/scrape` | `scrapeOption` (body string required) | `ApiKeyAuth` | `WebScrapeResponse` |  |
| web | `web.search` | `web-search` | `POST /web/search` | `request` (body string required) | `ApiKeyAuth` | `WebSearchResponse` |  |
| web | `web.techstack` | `web-techstack` | `POST /web/techstack` | `request` (body string required) | `ApiKeyAuth` | `WebTechstackResponse` |  |
