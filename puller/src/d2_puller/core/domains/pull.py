from datetime import datetime
from typing import Optional

from streamable import Stream

from 2d_puller.core.entities.pull import SourceRecord
from 2d_puller.infrastructure.ports.bronze_repository import BronzeRecordRepository
from 2d_puller.infrastructure.ports.provider import Provider


class Pull:
    def __init__(self, provider: Provider, sinker: BronzeRecordRepository) -> None:
        self._provider = provider
        self._repository = sinker

    def __call__(self, since_override: Optional[datetime] = None) -> int:
        # Init pulling parameters
        since = self._get_since(since_override)
        record_count = 0

        def count_record(record: SourceRecord) -> SourceRecord:
            nonlocal record_count
            record_count += 1
            return record

        list(
            Stream(self._provider.fetch(since))
            .map(count_record)
            .map(self._repository.save)
        )

        return record_count

    def _get_since(self, since_override: Optional[datetime]) -> datetime:
        return since_override or self._repository.get_last_pull_time()
