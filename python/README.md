# crawlora-web — Web Retrieval API client for Python

Python client for Crawlora's hosted Web Retrieval API. It exposes 9 API endpoints covering web search, page scraping, URL discovery, crawl jobs and results, and technology detection. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-python-homepage). A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. 

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-python-pricing)

## Install

```sh
python -m pip install crawlora-web
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=web-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_web import WebClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with WebClient(api_key=api_key) as client:
    result_1 = client.capabilities()
    print(result_1)
    result_2 = client.search(request={'q': 'Python language documentation', 'limit': 3})
    print(result_2)
```

The package also exports `Client` as an alias for `WebClient`. Operation
methods are available directly in snake_case and through the `web`
group. The async package client is `AsyncWebClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-web/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-web/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_web import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.capabilities()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-web/blob/main/examples/python.py) for a complete usage example.

## Supported Web Retrieval API endpoints

This package exposes every route below through direct snake_case methods and the `web` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-web/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.

## Workflow helpers

[Python and JavaScript examples](https://github.com/Crawlora-org/crawlora-web/blob/main/WORKFLOWS.md)
