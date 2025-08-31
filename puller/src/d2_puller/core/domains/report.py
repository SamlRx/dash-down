from datetime import datetime

from 2d_puller.core.entities.pull import SynchronizationReport


class PullReporter:
    def __init__(self, repository) -> None:
        self._repository = repository

    def __call__(self, count: int, start_time: datetime) -> None:
        self._repository.save_report(
            self._init_report(start_time, count)
        )

    def _init_report(self, start_time: datetime, record_count: int) -> None:
        self._repository.save_report(
            SynchronizationReport(
                uuid=uuid.uuid4(),
                started_at=start_time,
                ended_at=datetime.now(),
                count=record_count,
                adapter=type(self._provider).__name__,
            )
        )
