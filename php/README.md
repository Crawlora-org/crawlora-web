# Crawlora Web Retrieval API client for PHP (`crawlora/web`)

This PHP package calls Crawlora's hosted Web Retrieval API at `https://api.crawlora.net/api/v1`. It exposes 9 endpoints covering web search, page scraping, URL discovery, crawl jobs and results, and technology detection. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-php-pricing)

## Install

```sh
composer require crawlora/web
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Web\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("web-capabilities", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 9 API operations.

## Supported Web Retrieval API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-web/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-web). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-web/blob/main/docs/usage.md).
