# Web Retrieval clients for Crawlora

Official Crawlora client packages for the hosted Web Retrieval API. Access 9 API endpoints covering web search, page scraping, URL discovery, crawl jobs and results, and technology detection from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. Python and JavaScript helpers poll crawl jobs and scrape URL batches with bounded concurrency. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. 

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/web`](javascript/README.md)
- Python: [`crawlora-web`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-web`](go.mod)
- Ruby: [`crawlora-web`](ruby/README.md)
- Java: [`net.crawlora:crawlora-web:0.1.0`](java/README.md)
- PHP: [`crawlora/web`](php/README.md)
- Rust: [`crawlora-web`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 9 selected public Web Retrieval API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/web/capabilities` | `web-capabilities` | Get web retrieval capabilities and limits |
| `POST` | `/web/crawl` | `web-crawl` | Submit a bounded resumable web crawl |
| `GET` | `/web/crawl/{job_id}` | `web-crawl-status` | Read crawl job status and cumulative accounting |
| `POST` | `/web/crawl/{job_id}/cancel` | `web-crawl-cancel` | Request cooperative crawl cancellation |
| `GET` | `/web/crawl/{job_id}/results` | `web-crawl-results` | Read committed crawl outcomes |
| `POST` | `/web/map` | `web-map` | Map a public site |
| `POST` | `/web/scrape` | `web-scrape` | Scrape a URL into markdown, HTML, links or metadata |
| `POST` | `/web/search` | `web-search` | Search the public web |
| `POST` | `/web/techstack` | `web-techstack` | Tech stack — detect what a website is built with |

## License

MIT. See [LICENSE](LICENSE).

## Workflow helpers

[Python and JavaScript examples](./WORKFLOWS.md)
