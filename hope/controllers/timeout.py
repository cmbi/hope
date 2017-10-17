import logging
import signal

from hope.services.types import TimeoutError


_log = logging.getLogger(__name__)


def timeout_handler(signum, frame):
    raise TimeoutError("timed out")


def run_with_timeout(timeout_duration, f, args, kwargs):

    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(timeout_duration)

    try:
        return f(*args, *kwargs)
    finally:
        signal.alarm(0)
