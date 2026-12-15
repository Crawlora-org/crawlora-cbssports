# @crawlora-org/cbssports — CBS Sports API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted CBS Sports API.
It exposes 5 API endpoints for sports news, headlines, sections, articles, and authors through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-javascript-homepage). It does not run a browser or scrape CBS Sports locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by CBS Sports or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-javascript-pricing)

## Install

```sh
npm install @crawlora-org/cbssports
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { CBSSportsClient } from "@crawlora-org/cbssports";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CBSSportsClient({ apiKey });
const result1 = await client.news({});
console.log(result1);
const result2 = await client.sections({});
console.log(result2);
```

The client also exports `Client` as an alias for `CBSSportsClient`. Operation
methods are available directly in camelCase and through the `cbssports`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported CBS Sports API endpoints

This package exposes each route below as a direct method and through the `cbssports` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/cbssports/article` | `cbssports-article` | Get CBS Sports article content |
| `GET` | `/cbssports/author` | `cbssports-author` | Get a CBS Sports writer profile |
| `GET` | `/cbssports/headlines` | `cbssports-headlines` | Get CBS Sports section headlines |
| `GET` | `/cbssports/news` | `cbssports-news` | Get CBS Sports top stories |
| `GET` | `/cbssports/sections` | `cbssports-sections` | Get CBS Sports sections |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
