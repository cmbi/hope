
# Must be the sepamphore from multiprocessing, because of celery.
from multiprocessing import Semaphore


def trottle_calls(max_jobs):
    semaphore = Semaphore(max_jobs)

    def decorator(func):
        def wrapper(*args):
            semaphore.acquire()
            r = func(*args)
            semaphore.release()
            return r
        return wrapper
    return decorator
