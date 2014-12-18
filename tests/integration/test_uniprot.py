import os

from nose.tools import ok_, with_setup

from hope.services.uniprot import humsavar


def setup():
    from hope.default_settings import HUMSAVAR_URL
    humsavar.url = HUMSAVAR_URL
    humsavar.output_dir = '/tmp'


def teardown():
    pass


@with_setup(setup, teardown)
def test_humsavar_get_humsavar():
    humsavar_filename = os.path.join(humsavar.output_dir, 'humsavar.txt')
    try:
        humsavar.get_humsavar()
        ok_(os.path.exists(humsavar_filename))
    finally:
        os.remove(humsavar_filename)
