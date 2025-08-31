
from abc import ABC, abstractmethod
from typing import Optional, Iterator
from datetime import datetime


# Assuming BronzeRecord is already defined
class Provider(ABC):
    @abstractmethod
    def fetch(self, since: Optional[datetime] = None) -> Iterator["BronzeRecord"]:
        """
        Fetch records updated since the given datetime.
        If 'since' is None, fetch all records.
        """
        pass
