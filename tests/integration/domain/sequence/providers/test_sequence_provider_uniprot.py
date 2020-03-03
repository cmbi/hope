from nose.tools import with_setup, ok_

from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.services.mrs import mrs_search
from hope.services.helpers.cache import cache_manager as cache
from hope import settings

def setup():
    cache.disable()
    mrs_search.wsdl_url = settings.MRS_SEARCH_WSDL_URL
    mrs_search.endpoint_url  = settings.MRS_SEARCH_ENDPOINT_URL


def teardown():
    pass


@with_setup(setup, teardown)
def test_opsin():
    sequence = UniprotSequenceProvider.get_sequence('opsd_human')
    ok_(len(sequence) > 100)

