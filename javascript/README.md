# @crawlora-org/web — Web Retrieval API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Web Retrieval API.
It exposes 9 API endpoints for web search, page scraping, URL discovery, crawl jobs and results, and technology detection through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-javascript-homepage). Requests go to Crawlora's hosted API. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. 

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-javascript-pricing)

## Install

```sh
npm install @crawlora-org/web
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { WebClient } from "@crawlora-org/web";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new WebClient({ apiKey });
const result1 = await client.capabilities({});
console.log(result1);
const result2 = await client.search({ request: {"q": "Python language documentation", "limit": 3} });
console.log(result2);
```

The client also exports `Client` as an alias for `WebClient`. Operation
methods are available directly in camelCase and through the `web`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-web/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-web/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Web Retrieval API endpoints

This package exposes each route below as a direct method and through the `web` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-web/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.

## Workflow helpers

[Python and JavaScript examples](https://github.com/Crawlora-org/crawlora-web/blob/main/WORKFLOWS.md)
