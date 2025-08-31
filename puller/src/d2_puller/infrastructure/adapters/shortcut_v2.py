from datetime import datetime
from typing import Iterator, Optional

import requests

from d2_puller.core.entities.pull import SourceRecord
from d2_puller.infrastructure.adapters.shortcut import _ShortcutType
from d2_puller.infrastructure.ports.provider import Provider


class ShortcutAdapter:
    pass


class ShortcutProvider(Provider):
    def __init__(self, api_key: str, api_url: str):
        self._api_key = api_key
        self._api_url = api_url
        self._get = requests.get
        self._page_size = 100

    def fetch(self, since: Optional[datetime] = None) -> Iterator[SourceRecord]:
        if since is None:
            since = datetime(1970, 1, 1)
        for shortcut_type in _ShortcutType:
            adapter = ShortcutAdapter(
                api_key=self._api_key,
                api_url=self._api_url,
                shortcut_type=shortcut_type,
                get=self._get,
                page_size=self._page_size,
            )
            yield from adapter(since)