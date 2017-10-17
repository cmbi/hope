from hope.controllers.timeout import run_with_timeout
from hope.services.types import TimeoutError
from time import sleep


def test_too_long():
    try:
        run_with_timeout(10, sleep, [20], {})

        assert False
    except TimeoutError:
        pass


def test_in_time():
    run_with_timeout(1000, sleep, [5], {})


def test_executes():
    class _Tester(object):
        def __init__(self):
            self.b = False

        def run(self):
            self.b = True

    t = _Tester()

    run_with_timeout(10, t.run, [], {})

    assert t.b
