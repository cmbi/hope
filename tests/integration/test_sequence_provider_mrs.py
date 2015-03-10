from nose.tools import eq_, with_setup

from hope.default_settings import MRS_SEARCH_URL
from hope.domain.sequence.providers.mrs import MrsSequenceProvider
from hope.services.helpers.cache import cache_manager as cm
from hope.services.mrs import mrs_search


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })
    mrs_search.url = MRS_SEARCH_URL


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_get_sequence():
    sequence = MrsSequenceProvider.get_sequence('2Z0Z')
    eq_(sequence, 'MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRFLSRAPVAPTEEALRAHLEG' +
                  'LLGEPGRVNWAILFGKEVAGRISVIAPEPEHAKLELGTMLFKPFWGSPANKEAKYL' +
                  'LLRHAFEVLRAERVQFKVDLRNERSQRALEALGAVREGVLRKNRRLPDGAFRDDVV' +
                  'YSVLKEEWPGVKARLEARLYGASGNP')
