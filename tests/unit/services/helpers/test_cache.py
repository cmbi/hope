from time import time, sleep

from nose.tools import ok_, with_setup


from hope.services.helpers.cache import cache_manager as cm

def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.memory'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_delete():

    arg = 1

    cm.cache('redis')
    def get_time(x):
        return time()

    t = get_time(arg)

    sleep(1)

    ok_(get_time(arg) == t)

    cm.delete('redis', get_time, arg)

    ok_(get_time(arg) > t)
