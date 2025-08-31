from datetime import datetime
from typing import Annotated, Iterable

from aiohttp import ClientSession
from meatie import api_ref, endpoint
from meatie_aiohttp import Client
from pydantic import BaseModel, Field

from d2_puller.core.entities.pull import SourceRecord


class ShortcutMeatieClient(Client):
    def __init__(self, client_session: ClientSession) -> None:
        super().__init__(client_session)

    @endpoint("/stories")
    async def get_stories(self, since: datetime) -> Iterable[SourceRecord]:
        ...
