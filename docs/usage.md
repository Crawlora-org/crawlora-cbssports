# CBS Sports API endpoint reference and client usage

This reference lists all 5 public CBS Sports API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/cbssports`, `crawlora-cbssports`, and `crawlora-cbssports` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape CBS Sports locally; Crawlora is independent from and not endorsed by CBS Sports or its owners.

The package tracks the public API contract revision `sha256:49f62b51e0efe6cc2a2f8d4f7f57fce820cb2c9befa8c7868bc589a6ae6cb035` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `cbssports`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `article` | `article` | `cbssports.article` | `GET /cbssports/article` | `url` (query, required) | Get CBS Sports article content |
| `author` | `author` | `cbssports.author` | `GET /cbssports/author` | `slug` (query, optional), `url` (query, optional) | Get a CBS Sports writer profile |
| `headlines` | `headlines` | `cbssports.headlines` | `GET /cbssports/headlines` | `section` (query, required; values: `nfl`, `college-football`, `nba`, `college-basketball`, `womens-college-basketball`, `wnba`, `mlb`, `nhl`, `soccer`, `golf`, `tennis`, `ufc`, `mma`, `boxing`, `wwe`, `nascar`, `motor-sports`, `olympics`, `betting`, `prediction`, `general`) | Get CBS Sports section headlines |
| `news` | `news` | `cbssports.news` | `GET /cbssports/news` | — | Get CBS Sports top stories |
| `sections` | `sections` | `cbssports.sections` | `GET /cbssports/sections` | — | Get CBS Sports sections |

## Client forms

- JavaScript: import `CBSSportsClient` (also exported as `Client`) from `@crawlora-org/cbssports`; use `new CBSSportsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `CBSSportsClient` (also exported as `Client`) from `crawlora_cbssports`; use `with CBSSportsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCBSSportsClient`, used with `async with` and `await`.
- Rust: add `crawlora-cbssports` with Cargo; import `Client` and the generated operation parameter struct, then call `client.cbssports.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
