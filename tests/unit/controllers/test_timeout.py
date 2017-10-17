from nose.tools import eq_
import threading

from hope.controllers.timeout import run_with_timeout
from hope.services.types import TimeoutError
from time import sleep


def test_too_long():
    try:
        run_with_timeout(1, sleep, [2], {})

        assert False
    except TimeoutError:
        pass


def test_in_time():
    run_with_timeout(1000, sleep, [1], {})


def test_executes():

    def _test(x):
        return x + 1

    result = run_with_timeout(10, _test, [1], {})

    eq_(result, 2)


def test_kills():
    try:
        run_with_timeout(1, sleep, [1000], {})
    except TimeoutError:
        pass

    for t in threading.enumerate():
        assert not t.is_alive() or t == threading.current_thread()
