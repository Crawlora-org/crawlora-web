# Crawlora Web Retrieval API client for Java

The official Java client for Crawlora's hosted Web Retrieval API. It exposes 9 endpoints covering web search, page scraping, URL discovery, crawl jobs and results, and technology detection. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-web</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-java-console) to get an API key.

```java
import net.crawlora.web.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.capabilities(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Web Retrieval API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-web/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-web)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-java-api-docs)
