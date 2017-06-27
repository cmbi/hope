from time import time, sleep

from nose.tools import eq_, ok_, with_setup


from hope.services.helpers.cache import cache_manager as cm

def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.memory'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_delete():

    @cm.cache('redis')
    def get_time():
        return time()

    t1 = get_time()
    print(t1)

    t2 = get_time()
    print(t2)

    eq_(t2, t1)

    cm.delete('redis', get_time)

    t3 = get_time()
    print(t3)

    ok_(t3 > t1)
