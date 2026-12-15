# Crawlora CBS Sports JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cbssports | `cbssports.article` | `cbssports-article` | `GET /cbssports/article` | `url` (query string required) | `ApiKeyAuth` | `CbssportsArticleResponse` |  |
| cbssports | `cbssports.author` | `cbssports-author` | `GET /cbssports/author` | `slug` (query string)<br>`url` (query string) | `ApiKeyAuth` | `CbssportsAuthorResponse` |  |
| cbssports | `cbssports.headlines` | `cbssports-headlines` | `GET /cbssports/headlines` | `section` (query "nfl" \| "college-football" \| "nba" \| "college-basketball" \| "womens-college-basketball" \| "wnba" \| "mlb" \| "nhl" \| "soccer" \| "golf" \| "tennis" \| "ufc" \| "mma" \| "boxing" \| "wwe" \| "nascar" \| "motor-sports" \| "olympics" \| "betting" \| "prediction" \| "general" required) | `ApiKeyAuth` | `CbssportsHeadlinesResponse` |  |
| cbssports | `cbssports.news` | `cbssports-news` | `GET /cbssports/news` | none | `ApiKeyAuth` | `CbssportsNewsResponse` |  |
| cbssports | `cbssports.sections` | `cbssports-sections` | `GET /cbssports/sections` | none | `ApiKeyAuth` | `CbssportsSectionsResponse` |  |
