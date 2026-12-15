# Crawlora CBS Sports API client for Ruby (`crawlora-cbssports`)

This Ruby gem calls Crawlora's hosted CBS Sports API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering sports news, headlines, sections, articles, and authors; it does not call or scrape CBS Sports directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-pricing)

## Install

```ruby
gem "crawlora-cbssports"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/cbssports"

client = Crawlora::Cbssports::Client.new
result = client.request("cbssports-news", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 5 API operations.

```ruby
client = Crawlora::Cbssports::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported CBS Sports API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-cbssports/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/cbssports/article` | `cbssports-article` | Get CBS Sports article content |
| `GET` | `/cbssports/author` | `cbssports-author` | Get a CBS Sports writer profile |
| `GET` | `/cbssports/headlines` | `cbssports-headlines` | Get CBS Sports section headlines |
| `GET` | `/cbssports/news` | `cbssports-news` | Get CBS Sports top stories |
| `GET` | `/cbssports/sections` | `cbssports-sections` | Get CBS Sports sections |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cbssports-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-cbssports) for account setup, the API operation reference, and release history.
