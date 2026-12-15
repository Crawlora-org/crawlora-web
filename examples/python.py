import os

from crawlora_web import WebClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with WebClient(api_key=api_key) as client:
    capabilities = client.capabilities()
    print('capabilities', capabilities)
    search = client.search(request={'q': 'Python language documentation', 'limit': 3})
    print('search', search)
