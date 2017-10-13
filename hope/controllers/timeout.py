from threading import Thread


class _TimeoutThread(Thread):
    def __init__(self, target, args, kwargs):
        Thread.__init__(self)

        self._target = target
        self._args = args
        self._kwargs = kwargs
        self.result = None

    def run(self):
        self.result = self._target(*self._args, **self._kwargs)

class TimeoutError(Exception):
    pass


def run_with_timeout(timeout, f, *args, **kwargs):
    t = _TimeoutThread(target=f, args=args, kwargs=kwargs)
    t.start()

    t.join(timeout)
    if t.is_alive():
        raise TimeoutError("{} timed out".format(f.__name__))
    
    return t.result
