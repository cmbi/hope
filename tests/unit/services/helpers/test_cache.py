from time import time, sleep

from nose.tools import eq_, ok_, with_setup
from mock import patch

from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.lock_timeout = 5
    cm.expiration_time = 1000


def teardown():
    pass


class _FakeRedisClient(object):

    def __init__(self):
        self._d = {}

    def get(self, key):
        if key in self._d:
            return self._d[key]
        else:
            return None

    def set(self, key, value):
        self._d[key] = value

    def delete(self, key):
        self._d.pop(key)


@patch('hope.services.helpers.cache.cache_manager._get_redis')
@patch('redis.lock.Lock.acquire')
@patch('redis.lock.Lock.release')
@with_setup(setup, teardown)
def test_cache(mock_release, mock_acquire, mock_get_redis):

    mock_acquire.return_value = True
    mock_release.return_value = None

    mock_get_redis.return_value = _FakeRedisClient()

    @cm.cache()
    def get_time():
        return time()

    t1 = get_time()

    sleep(1)

    t2 = get_time()

    eq_(t2, t1)

    cm.delete(get_time)

    t3 = get_time()

    ok_(t3 > t1)
