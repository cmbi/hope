import logging

from threading import Thread

from hope.services.types import TimeoutError


_log = logging.getLogger(__name__)


class _TimeoutThread(Thread):
    def __init__(self, t, args, kwargs):
        Thread.__init__(self)

        self._target = t
        self._args = args
        self._kwargs = kwargs
        self.result = None
        self.exception = None

    def run(self):
        try:
            self.result = self._target(*self._args, **self._kwargs)
        except Exception as ex:
            _log.error("exception in timeout thread: {}".format(ex))
            self.exception = ex


def run_with_timeout(timeout, f, args, kwargs):
    t = _TimeoutThread(f, args, kwargs)
    t.start()

    _log.debug('waiting for {} to complete'.format(f.__name__))

    t.join(timeout)
    if t.is_alive():
        raise TimeoutError("{} timed out".format(f.__name__))

    if t.exception is None:
        return t.result
    else:
        raise t.exception
