import logging
import uuid
from datetime import datetime
from enum import Enum
from logging import Logger
from typing import Iterator, Optional, Dict, Any, Callable, List, Iterable

from streamable import Stream
import requests

from d2_puller.core.entities.pull import SourceRecord
from d2_puller.infrastructure.ports.provider import Provider

_LOGGER: Logger = logging.getLogger(__name__)


class _ShortcutType(Enum):
    STORY = ("story", "stories/search")
    EPIC = ("epic", "epics")
    MEMBER = ("member", "members")
    PROJECT = ("project", "projects")
    WORKSPACE = ("workspace", "workspaces")


class ShortcutSearcher:
    def __init__(self, api_key: str, api_url: str, get: Callable):
        self._api_key = api_key
        self._api_url = api_url
        self._get = get

    def search(self, query: str) -> Optional[Dict]:
        response = self._get(
            f"{self._api_url}/search",
            headers={"Shortcut-Token": self._api_key},
            params={"query": query},
        )
        if response.status_code == 200:
            return response.json()
        _LOGGER.error("Error searching Shortcut: %s %s", response.status_code, response.text[:500])
        return None


class ShortcutFetcher:
    def __init__(self,
                 api_key:str,
                 api_url: str,
                 shortcut_type: _ShortcutType,
                 get: Callable,
                 page_size: int,
                 ):
        self._api_key = api_key
        self._api_url = api_url
        self._source_type = shortcut_type.value[0]
        self._uri = shortcut_type.value[1]
        self._get = get
        self._page_size = page_size

    def __call__(self, since: Optional[datetime] = None) -> Iterator[SourceRecord]:
        yield from (
            Stream(self._paginate(lambda token: self._fetch_page(since, token)))
            .map(lambda data: self._to_source_record(data, self._source_type))
        )

    def _fetch_page(self, since: datetime, next_page_token: Optional[str]) -> Optional[Dict]:
        query = {"query": f"updated-after:{since}", "page_size": self._page_size}
        if next_page_token:
            query["next"] = next_page_token
        return self._client_get(self._uri, query)

    def _client_get(self, uri: str, params: Optional[Dict[str, Any]] = None) -> Optional[Dict]:
        response = self._get(
            f"{self._api_url}/{uri}",
            headers={"Shortcut-Token": self._api_key},
            params=params,
        )
        if response.status_code == 200:
            return response.json()
        _LOGGER.error("Error fetching %s: %s %s", uri, response.status_code, response.text[:500])
        return None

    @staticmethod
    def _paginate(fetch_page: Callable[[Optional[str]], Optional[Dict]]) -> Iterator[Dict]:
        next_page_token = None
        while True:
            page = fetch_page(next_page_token)
            if not page:
                break
            yield from page.get("data", [])
            next_page_token = page.get("next")
            if not next_page_token:
                break

    @staticmethod
    def _to_source_record(data: Dict, source_type: str) -> SourceRecord:
        return SourceRecord(
            uuid=uuid.uuid4(),
            created_at=datetime.now(),
            updated_at=datetime.now(),
            raw_data=data,
            source_type=source_type,
        )


class ShortcutProvider(Provider):

    def _build_standard_fetchers(self) -> List[ShortcutFetcher]:
        return list(Stream(_ShortcutType).map(
            lambda t: ShortcutFetcher(
                api_key=self._api_key,
                api_url=self._api_url,
                shortcut_type=t,
                get=self._get,
                page_size=self._page_size
            )
        ))

    def __init__(self,
                 api_key: str,
                 api_url: str,
                 get: Callable = requests.get,
                 page_size: int = 100,
                 fetchers: Optional[Iterable[ShortcutFetcher]] = None) -> None:
        self._api_key = api_key
        self._api_url = api_url
        self._get = get
        self._page_size = page_size
        self._fetchers: List[ShortcutFetcher] = fetchers or self._build_standard_fetchers()

    def fetch(self, since: Optional[datetime] = None) -> Iterator[SourceRecord]:
        for fetcher in self._fetchers:
            yield from fetcher(since)

