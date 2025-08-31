from abc import abstractmethod, ABC
from datetime import datetime

from 2d_puller.core.entities.pull import SourceRecord, SynchronizationReport


class BronzeRecordRepository(ABC):

    @abstractmethod
    def save(self, bronze_data: SourceRecord) -> None:
        pass


class BronzeReportRepository(ABC):

    @abstractmethod
    def save(self, report: SynchronizationReport) -> None:
        pass

    @abstractmethod
    def get_last_report_start_time(self) -> datetime:
        pass