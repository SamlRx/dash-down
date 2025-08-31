from datetime import datetime
from typing import TypeVar, Type, ClassVar, Generic
from uuid import UUID

from pydantic import BaseModel

class SourceRecord(BaseModel):
    uuid: UUID
    created_at: datetime
    updated_at: datetime
    source_type: str
    raw_data: dict

class SynchronizationReport(BaseModel):
    uuid: UUID
    started_at: datetime
    ended_at: datetime
    count: int
    adapter: str