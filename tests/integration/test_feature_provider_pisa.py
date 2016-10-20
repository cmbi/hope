from nose.tools import eq_, with_setup

from hope.default_settings import MRS_SEARCH_URL, PISA_URL, WHATIF_URL
from hope.domain.features.providers.pisa import PisaFeatureProvider
from hope.services.helpers.cache import cache_manager as cm
from hope.services.pisa import pisa
from hope.services.whatif import whatif
from hope.services.mrs import mrs_search


whatif.url = WHATIF_URL
pisa.url = PISA_URL
mrs_search.url = MRS_SEARCH_URL


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_get_features():
    features = PisaFeatureProvider.get_features('1AUK')
