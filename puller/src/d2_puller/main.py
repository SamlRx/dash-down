from datetime import datetime
from typing import Optional

from 2d_puller.core.domains import Pull, PullReporter
from 2d_puller.infrastructure.adapters.shortcut import ShortcutProvider
from 2d_puller.infrastructure.ports.bronze_repository import BronzeRecordRepository


API_KEY = "your_api_key"
API_URL = "https://api.app.shortcut.com/api/v3"
def run(since_override: Optional[datetime] =None) -> None:
    # Init repositories
    repository = BronzeRecordRepository()

    # Init adapters
    provider = ShortcutProvider(API_KEY, API_URL)

    # Init domains
    puller = Pull(provider, repository)
    reporter = PullReporter(repository)

    # Run the main process
    start_time = datetime.now()
    result=puller(since_override=since_override)
    reporter(result, start_time)


def __main__(argv: list[str]) -> None:
    run(argv[1] if len(argv) > 1 else None)
    