# CBS Sports clients for Crawlora

Official Crawlora client packages for the hosted CBS Sports API. Access 5 API endpoints covering sports news, headlines, sections, articles, and authors from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape CBS Sports locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by CBS Sports or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/cbssports`](javascript/README.md)
- Python: [`crawlora-cbssports`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-cbssports`](go.mod)
- Ruby: [`crawlora-cbssports`](ruby/README.md)
- Java: [`net.crawlora:crawlora-cbssports:0.1.0`](java/README.md)
- PHP: [`crawlora/cbssports`](php/README.md)
- Rust: [`crawlora-cbssports`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public CBS Sports API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/cbssports/article` | `cbssports-article` | Get CBS Sports article content |
| `GET` | `/cbssports/author` | `cbssports-author` | Get a CBS Sports writer profile |
| `GET` | `/cbssports/headlines` | `cbssports-headlines` | Get CBS Sports section headlines |
| `GET` | `/cbssports/news` | `cbssports-news` | Get CBS Sports top stories |
| `GET` | `/cbssports/sections` | `cbssports-sections` | Get CBS Sports sections |

## License

MIT. See [LICENSE](LICENSE).
