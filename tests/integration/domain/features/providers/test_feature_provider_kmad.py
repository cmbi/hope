from nose.tools import ok_, with_setup
from nose.plugins.attrib import attr

from hope.default_settings import KMAD_URL
from hope.domain.features.providers.kmad import KmadFeatureProvider
from hope.services.helpers.cache import cache_manager as cm
from hope.services.kmad import kmad


kmad.url = KMAD_URL


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@attr('disabled')
@with_setup(setup, teardown)
def test_get_features():
    sequence = "MKTALILLSILGMACAFSMKNLHRRVKIEDSEENGVFKYRPRYYLYKHAYFYPHLKRFPV"\
               "QGSSDSSEENGDDSSEEEEEEEETSNEGENNEESNEDEDSEAENTTLSATTLGYGEDATP"\
               "GTGYTGLAAIQLPKKAGDITNKATKEKESDEEEEEEEEGNENEESEAEVDENEQGINGTS"\
               "TNSTEAENGNGSSGGDNGEEGEEESVTGANAEDTTETGRQGKGTSKTTTSPNGGFEPTTP"\
               "PQVYRTTSPPFGKTTTVEYEGEYEYTGANEYDNGYEIYESENGEPRGDNYRAYEDEYSYF"\
               "KGQGYDGYDGQNYYHHQ"

    kmad_result = KmadFeatureProvider.get_features(sequence, 104, 'W')
    ok_(len(kmad_result) > 0)
    assert False


@attr('disabled')
@with_setup(setup, teardown)
def test_get_disorder_features():
    sequence = "MKTALILLSILGMACAFSMKNLHRRVKIEDSEENGVFKYRPRYYLYKHAYFYPHLKRFPVQ" \
               "GSSDSSEENGDDSSEEEEEEEETSNEGENNEESNEDEDSEAENTTLSATTLGYGEDATPGT" \
               "GYTGLAAIQLPKKAGDITNKATKEKESDEEEEEEEEGNENEESEAEVDENEQGINGTS"

    kmad_result = KmadFeatureProvider._get_disorder_features(sequence)
    ok_(len(kmad_result) > 0)
