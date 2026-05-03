import logging
import time
from collections.abc import Callable
from typing import TypeVar

import requests

logger = logging.getLogger("poputchik.http")
T = TypeVar("T")


def with_retries(fn: Callable[[], T], operation: str, retries: int = 3, base_delay: float = 0.6) -> T:
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            return fn()
        except requests.RequestException as exc:
            last_error = exc
            logger.warning(
                "HTTP operation failed",
                extra={"operation": operation, "attempt": attempt, "retries": retries, "error": str(exc)},
            )
            if attempt < retries:
                time.sleep(base_delay * attempt)

    assert last_error is not None
    raise last_error
