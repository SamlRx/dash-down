from datetime import datetime

from 2d_puller.core.entities.pull import SourceRecord
from 2d_puller.infrastructure.ports.bronze_repository import BronzeRecordRepository, BronzeReportRepository


class BronzeRecordDucklakeAdapter(BronzeRecordRepository):

    def __init__(self) -> None:
        pass

    def save(self, bronze_data: SourceRecord) -> None:
        raise NotImplementedError("Method not implemented yet")

class BronzeReportDucklakeAdapter(BronzeReportRepository):

    def __init__(self) -> None:
        pass

    def get_last_report_start_time(self) -> datetime:
        pass

    def save(self, bronze_data: SourceRecord) -> None:
        pass
