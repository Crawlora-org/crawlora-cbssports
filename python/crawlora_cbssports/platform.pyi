from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelPublicnewsSectionsResponseDoc = TypedDict('ModelPublicnewsSectionsResponseDoc', {
    'data': NotRequired[ModelNewsplatformSectionsResponse],
}, total=False)

ModelNewsplatformSectionsResponse = TypedDict('ModelNewsplatformSectionsResponse', {
    'sections': NotRequired[list[ModelNewsplatformSection]],
}, total=False)

ModelNewsplatformSection = TypedDict('ModelNewsplatformSection', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPublicnewsNewsResponseDoc = TypedDict('ModelPublicnewsNewsResponseDoc', {
    'data': NotRequired[ModelNewsplatformNewsResponse],
}, total=False)

ModelNewsplatformNewsResponse = TypedDict('ModelNewsplatformNewsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelNewsplatformHeadlineItem]],
}, total=False)

ModelNewsplatformHeadlineItem = TypedDict('ModelNewsplatformHeadlineItem', {
    'author': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'published_at': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPublicnewsHeadlinesResponseDoc = TypedDict('ModelPublicnewsHeadlinesResponseDoc', {
    'data': NotRequired[ModelNewsplatformHeadlinesResponse],
}, total=False)

ModelNewsplatformHeadlinesResponse = TypedDict('ModelNewsplatformHeadlinesResponse', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelNewsplatformHeadlineItem]],
    'section': NotRequired[str],
}, total=False)

ModelPublicnewsCbsSportsAuthorResponseDoc = TypedDict('ModelPublicnewsCbsSportsAuthorResponseDoc', {
    'data': NotRequired[ModelCbssportsAuthorResponse],
}, total=False)

ModelCbssportsAuthorResponse = TypedDict('ModelCbssportsAuthorResponse', {
    'articles': NotRequired[list[ModelCbssportsAuthorArticle]],
    'bio': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'twitter': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCbssportsAuthorArticle = TypedDict('ModelCbssportsAuthorArticle', {
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPublicnewsArticleResponseDoc = TypedDict('ModelPublicnewsArticleResponseDoc', {
    'data': NotRequired[ModelNewsplatformArticleResponse],
}, total=False)

ModelNewsplatformArticleResponse = TypedDict('ModelNewsplatformArticleResponse', {
    'authors': NotRequired[list[str]],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'paragraphs': NotRequired[list[str]],
    'paywalled': NotRequired[bool],
    'published_at': NotRequired[str],
    'section': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

CbssportsArticleResponse = ModelPublicnewsArticleResponseDoc
CbssportsArticleParams = TypedDict('CbssportsArticleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

CbssportsAuthorResponse = ModelPublicnewsCbsSportsAuthorResponseDoc
CbssportsAuthorParams = TypedDict('CbssportsAuthorParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

CbssportsHeadlinesResponse = ModelPublicnewsHeadlinesResponseDoc
CbssportsHeadlinesParams = TypedDict('CbssportsHeadlinesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section': Required[Literal['nfl', 'college-football', 'nba', 'college-basketball', 'womens-college-basketball', 'wnba', 'mlb', 'nhl', 'soccer', 'golf', 'tennis', 'ufc', 'mma', 'boxing', 'wwe', 'nascar', 'motor-sports', 'olympics', 'betting', 'prediction', 'general']],
}, total=False)

CbssportsNewsResponse = ModelPublicnewsNewsResponseDoc
CbssportsNewsParams = TypedDict('CbssportsNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CbssportsSectionsResponse = ModelPublicnewsSectionsResponseDoc
CbssportsSectionsParams = TypedDict('CbssportsSectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class CbssportsGroup:
    @overload
    def article(self, **params: Unpack[CbssportsArticleStreamParams]) -> BinaryIO: ...
    @overload
    def article(self, **params: Unpack[CbssportsArticleTextResponseParams]) -> str: ...
    @overload
    def article(self, **params: Unpack[CbssportsArticleDefaultParams]) -> CbssportsArticleResponse: ...
    @overload
    def author(self, **params: Unpack[CbssportsAuthorStreamParams]) -> BinaryIO: ...
    @overload
    def author(self, **params: Unpack[CbssportsAuthorTextResponseParams]) -> str: ...
    @overload
    def author(self, **params: Unpack[CbssportsAuthorDefaultParams]) -> CbssportsAuthorResponse: ...
    @overload
    def headlines(self, **params: Unpack[CbssportsHeadlinesStreamParams]) -> BinaryIO: ...
    @overload
    def headlines(self, **params: Unpack[CbssportsHeadlinesTextResponseParams]) -> str: ...
    @overload
    def headlines(self, **params: Unpack[CbssportsHeadlinesDefaultParams]) -> CbssportsHeadlinesResponse: ...
    @overload
    def news(self, **params: Unpack[CbssportsNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[CbssportsNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[CbssportsNewsDefaultParams]) -> CbssportsNewsResponse: ...
    @overload
    def sections(self, **params: Unpack[CbssportsSectionsStreamParams]) -> BinaryIO: ...
    @overload
    def sections(self, **params: Unpack[CbssportsSectionsTextResponseParams]) -> str: ...
    @overload
    def sections(self, **params: Unpack[CbssportsSectionsDefaultParams]) -> CbssportsSectionsResponse: ...

OperationId = Literal[
    'cbssports-article',
    'cbssports-author',
    'cbssports-headlines',
    'cbssports-news',
    'cbssports-sections',
]

class CrawloraClient:
    cbssports: CbssportsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cbssports-article'],
        params: CbssportsArticleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsArticleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cbssports-author'],
        params: CbssportsAuthorParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsAuthorResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cbssports-headlines'],
        params: CbssportsHeadlinesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsHeadlinesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cbssports-news'],
        params: CbssportsNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cbssports-sections'],
        params: CbssportsSectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsSectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['cbssports-article'],
        params: CbssportsArticleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsArticleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cbssports-author'],
        params: CbssportsAuthorParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsAuthorResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cbssports-headlines'],
        params: CbssportsHeadlinesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsHeadlinesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cbssports-news'],
        params: CbssportsNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cbssports-sections'],
        params: CbssportsSectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CbssportsSectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CBSSportsClient(CrawloraClient):
    def __enter__(self) -> CBSSportsClient: ...
    @overload
    def article(self, **params: Unpack[CbssportsArticleStreamParams]) -> BinaryIO: ...
    @overload
    def article(self, **params: Unpack[CbssportsArticleTextResponseParams]) -> str: ...
    @overload
    def article(self, **params: Unpack[CbssportsArticleDefaultParams]) -> CbssportsArticleResponse: ...
    @overload
    def author(self, **params: Unpack[CbssportsAuthorStreamParams]) -> BinaryIO: ...
    @overload
    def author(self, **params: Unpack[CbssportsAuthorTextResponseParams]) -> str: ...
    @overload
    def author(self, **params: Unpack[CbssportsAuthorDefaultParams]) -> CbssportsAuthorResponse: ...
    @overload
    def headlines(self, **params: Unpack[CbssportsHeadlinesStreamParams]) -> BinaryIO: ...
    @overload
    def headlines(self, **params: Unpack[CbssportsHeadlinesTextResponseParams]) -> str: ...
    @overload
    def headlines(self, **params: Unpack[CbssportsHeadlinesDefaultParams]) -> CbssportsHeadlinesResponse: ...
    @overload
    def news(self, **params: Unpack[CbssportsNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[CbssportsNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[CbssportsNewsDefaultParams]) -> CbssportsNewsResponse: ...
    @overload
    def sections(self, **params: Unpack[CbssportsSectionsStreamParams]) -> BinaryIO: ...
    @overload
    def sections(self, **params: Unpack[CbssportsSectionsTextResponseParams]) -> str: ...
    @overload
    def sections(self, **params: Unpack[CbssportsSectionsDefaultParams]) -> CbssportsSectionsResponse: ...

class AsyncCBSSportsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCBSSportsClient: ...
    cbssports: _AsyncCbssportsGroup
    @overload
    async def article(self, **params: Unpack[CbssportsArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def article(self, **params: Unpack[CbssportsArticleTextResponseParams]) -> str: ...
    @overload
    async def article(self, **params: Unpack[CbssportsArticleDefaultParams]) -> CbssportsArticleResponse: ...
    @overload
    async def author(self, **params: Unpack[CbssportsAuthorStreamParams]) -> BinaryIO: ...
    @overload
    async def author(self, **params: Unpack[CbssportsAuthorTextResponseParams]) -> str: ...
    @overload
    async def author(self, **params: Unpack[CbssportsAuthorDefaultParams]) -> CbssportsAuthorResponse: ...
    @overload
    async def headlines(self, **params: Unpack[CbssportsHeadlinesStreamParams]) -> BinaryIO: ...
    @overload
    async def headlines(self, **params: Unpack[CbssportsHeadlinesTextResponseParams]) -> str: ...
    @overload
    async def headlines(self, **params: Unpack[CbssportsHeadlinesDefaultParams]) -> CbssportsHeadlinesResponse: ...
    @overload
    async def news(self, **params: Unpack[CbssportsNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[CbssportsNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[CbssportsNewsDefaultParams]) -> CbssportsNewsResponse: ...
    @overload
    async def sections(self, **params: Unpack[CbssportsSectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sections(self, **params: Unpack[CbssportsSectionsTextResponseParams]) -> str: ...
    @overload
    async def sections(self, **params: Unpack[CbssportsSectionsDefaultParams]) -> CbssportsSectionsResponse: ...

class _AsyncCbssportsGroup:
    @overload
    async def article(self, **params: Unpack[CbssportsArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def article(self, **params: Unpack[CbssportsArticleTextResponseParams]) -> str: ...
    @overload
    async def article(self, **params: Unpack[CbssportsArticleDefaultParams]) -> CbssportsArticleResponse: ...
    @overload
    async def author(self, **params: Unpack[CbssportsAuthorStreamParams]) -> BinaryIO: ...
    @overload
    async def author(self, **params: Unpack[CbssportsAuthorTextResponseParams]) -> str: ...
    @overload
    async def author(self, **params: Unpack[CbssportsAuthorDefaultParams]) -> CbssportsAuthorResponse: ...
    @overload
    async def headlines(self, **params: Unpack[CbssportsHeadlinesStreamParams]) -> BinaryIO: ...
    @overload
    async def headlines(self, **params: Unpack[CbssportsHeadlinesTextResponseParams]) -> str: ...
    @overload
    async def headlines(self, **params: Unpack[CbssportsHeadlinesDefaultParams]) -> CbssportsHeadlinesResponse: ...
    @overload
    async def news(self, **params: Unpack[CbssportsNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[CbssportsNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[CbssportsNewsDefaultParams]) -> CbssportsNewsResponse: ...
    @overload
    async def sections(self, **params: Unpack[CbssportsSectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sections(self, **params: Unpack[CbssportsSectionsTextResponseParams]) -> str: ...
    @overload
    async def sections(self, **params: Unpack[CbssportsSectionsDefaultParams]) -> CbssportsSectionsResponse: ...

CbssportsArticleDefaultParams = TypedDict('CbssportsArticleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

CbssportsArticleTextResponseParams = TypedDict('CbssportsArticleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

CbssportsArticleStreamParams = TypedDict('CbssportsArticleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

CbssportsAuthorDefaultParams = TypedDict('CbssportsAuthorDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

CbssportsAuthorTextResponseParams = TypedDict('CbssportsAuthorTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

CbssportsAuthorStreamParams = TypedDict('CbssportsAuthorStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

CbssportsHeadlinesDefaultParams = TypedDict('CbssportsHeadlinesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section': Required[Literal['nfl', 'college-football', 'nba', 'college-basketball', 'womens-college-basketball', 'wnba', 'mlb', 'nhl', 'soccer', 'golf', 'tennis', 'ufc', 'mma', 'boxing', 'wwe', 'nascar', 'motor-sports', 'olympics', 'betting', 'prediction', 'general']],
}, total=False)

CbssportsHeadlinesTextResponseParams = TypedDict('CbssportsHeadlinesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section': Required[Literal['nfl', 'college-football', 'nba', 'college-basketball', 'womens-college-basketball', 'wnba', 'mlb', 'nhl', 'soccer', 'golf', 'tennis', 'ufc', 'mma', 'boxing', 'wwe', 'nascar', 'motor-sports', 'olympics', 'betting', 'prediction', 'general']],
}, total=False)

CbssportsHeadlinesStreamParams = TypedDict('CbssportsHeadlinesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section': Required[Literal['nfl', 'college-football', 'nba', 'college-basketball', 'womens-college-basketball', 'wnba', 'mlb', 'nhl', 'soccer', 'golf', 'tennis', 'ufc', 'mma', 'boxing', 'wwe', 'nascar', 'motor-sports', 'olympics', 'betting', 'prediction', 'general']],
}, total=False)

CbssportsNewsDefaultParams = TypedDict('CbssportsNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CbssportsNewsTextResponseParams = TypedDict('CbssportsNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CbssportsNewsStreamParams = TypedDict('CbssportsNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CbssportsSectionsDefaultParams = TypedDict('CbssportsSectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CbssportsSectionsTextResponseParams = TypedDict('CbssportsSectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CbssportsSectionsStreamParams = TypedDict('CbssportsSectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
