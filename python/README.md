# crawlora-cbssports — CBS Sports API client for Python

Python client for Crawlora's hosted CBS Sports API. It exposes 5 API endpoints covering sports news, headlines, sections, articles, and authors. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-python-homepage); the package does not run a browser or scrape
CBS Sports locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
CBS Sports or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-python-pricing)

## Install

```sh
python -m pip install crawlora-cbssports
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_cbssports import CBSSportsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CBSSportsClient(api_key=api_key) as client:
    result_1 = client.news()
    print(result_1)
    result_2 = client.sections()
    print(result_2)
```

The package also exports `Client` as an alias for `CBSSportsClient`. Operation
methods are available directly in snake_case and through the `cbssports`
group. The async package client is `AsyncCBSSportsClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_cbssports import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.news()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/examples/python.py) for a complete usage example.

## Supported CBS Sports API endpoints

This package exposes every route below through direct snake_case methods and the `cbssports` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/cbssports/article` | `cbssports-article` | Get CBS Sports article content |
| `GET` | `/cbssports/author` | `cbssports-author` | Get a CBS Sports writer profile |
| `GET` | `/cbssports/headlines` | `cbssports-headlines` | Get CBS Sports section headlines |
| `GET` | `/cbssports/news` | `cbssports-news` | Get CBS Sports top stories |
| `GET` | `/cbssports/sections` | `cbssports-sections` | Get CBS Sports sections |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
