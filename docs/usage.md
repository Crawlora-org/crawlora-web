# Web Retrieval API endpoint reference and client usage

This reference lists all 9 public Web Retrieval API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/web`, `crawlora-web`, and `crawlora-web` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. 

The package tracks the public API contract revision `sha256:0925c19208ddb259be15324b0a766d2846650b68ee11dc2c5837b13e20d2cf1d` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `web`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `capabilities` | `capabilities` | `web.capabilities` | `GET /web/capabilities` | — | Get web retrieval capabilities and limits |
| `crawl` | `crawl` | `web.crawl` | `POST /web/crawl` | `request` (body, required) | Submit a bounded resumable web crawl |
| `crawlCancel` | `crawl_cancel` | `web.crawl_cancel` | `POST /web/crawl/{job_id}/cancel` | `job_id` (path, required) | Request cooperative crawl cancellation |
| `crawlResults` | `crawl_results` | `web.crawl_results` | `GET /web/crawl/{job_id}/results` | `job_id` (path, required), `cursor` (query, optional), `limit` (query, optional) | Read committed crawl outcomes |
| `crawlStatus` | `crawl_status` | `web.crawl_status` | `GET /web/crawl/{job_id}` | `job_id` (path, required) | Read crawl job status and cumulative accounting |
| `map` | `map` | `web.map` | `POST /web/map` | `request` (body, required) | Map a public site |
| `scrape` | `scrape` | `web.scrape` | `POST /web/scrape` | `scrapeOption` (body, required) | Scrape a URL into markdown, HTML, links or metadata |
| `search` | `search` | `web.search` | `POST /web/search` | `request` (body, required) | Search the public web |
| `techstack` | `techstack` | `web.techstack` | `POST /web/techstack` | `request` (body, required) | Tech stack — detect what a website is built with |

## Client forms

- JavaScript: import `WebClient` (also exported as `Client`) from `@crawlora-org/web`; use `new WebClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `WebClient` (also exported as `Client`) from `crawlora_web`; use `with WebClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncWebClient`, used with `async with` and `await`.
- Rust: add `crawlora-web` with Cargo; import `Client` and the generated operation parameter struct, then call `client.web.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-web/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
