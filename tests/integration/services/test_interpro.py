from nose.tools import ok_, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.interpro import InterproService


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_run():
    from hope.default_settings import INTERPRO_URL

    service = InterproService(INTERPRO_URL)
    result = service.run("TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN")

    ok_("protein-matches" in result)
