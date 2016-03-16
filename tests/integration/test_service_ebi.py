from nose.tools import eq_, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.ebi import EmbossWaterService


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_run():
    from hope.default_settings import EMBOSSWATER_URL

    service = EmbossWaterService(EMBOSSWATER_URL)
    result = service.run(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN",
        "TTCCPSIVARSNFNVCRLPGEAICATYTGCIIIPGATCPGDYAN"
    )

    eq_(result['sequencea'], u"TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN")
    eq_(result['sequenceb'], u"TTCCPSIVARSNFNVCRLPG--EAICATYTGCIIIPGATCPGDYAN")
