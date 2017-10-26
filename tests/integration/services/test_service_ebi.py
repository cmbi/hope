from nose.tools import eq_, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.ebi import EmbossWaterService, EmbossNeedleService


def setup():
    cm.disable()


def teardown():
    cm.enable()


@with_setup(setup, teardown)
def test_water():
    from hope.settings import EMBOSSWATER_URL

    service = EmbossWaterService(EMBOSSWATER_URL)
    result = service.run(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN",
        "TTCCPSIVARSNFNVCRLPGEAICATYTGCIIIPGATCPGDYAN"
    )

    eq_(result['sequencea'], "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN")
    eq_(result['sequenceb'], "TTCCPSIVARSNFNVCRLPG--EAICATYTGCIIIPGATCPGDYAN")

@with_setup(setup, teardown)
def test_needle():
    from hope.settings import EMBOSSNEEDLE_URL

    service = EmbossNeedleService(EMBOSSNEEDLE_URL)
    result = service.run(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN",
        "TTCCPSIVARSNFNVCRLPGEAICATYTGCIIIPGATCPGDYAN"
    )

    eq_(result['sequencea'], "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN")
    eq_(result['sequenceb'], "TTCCPSIVARSNFNVCRLPG--EAICATYTGCIIIPGATCPGDYAN")
