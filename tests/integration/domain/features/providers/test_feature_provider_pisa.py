from nose.tools import eq_, with_setup

from hope.settings import MRS_SEARCH_WSDL_URL, MRS_SEARCH_ENDPOINT_URL, PISA_URL, WHATIF_URL
from hope.domain.features.providers.pisa import PisaFeatureProvider
from hope.services.helpers.cache import cache_manager as cm
from hope.services.pisa import pisa
from hope.services.whatif import whatif, pdb_downloader
from hope.services.mrs import mrs_search


pdb_downloader.url = WHATIF_URL
whatif.url = WHATIF_URL
pisa.url = PISA_URL
mrs_search.wsdl_url = MRS_SEARCH_WSDL_URL
mrs_search.endpoint_url = MRS_SEARCH_ENDPOINT_URL


def setup():
    cm.disable()


def teardown():
    cm.enable()


@with_setup(setup, teardown)
def test_get_features():
    features = PisaFeatureProvider.get_features('1AUK')
