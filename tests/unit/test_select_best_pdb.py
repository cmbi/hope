from nose.tools import eq_, with_setup

from hope.domain.method import _pick_best_pdb_hit

from hope.services.helpers.cache import cache_manager as cm
from hope.services.mrs import mrs_search

def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })
    mrs_search.url = 'http://mrs.cmbi.umcn.nl/mrsws/search/wsdl'
def teardown():
    cm.reset()

@with_setup(setup, teardown)
def test_compare_pdb ():

    seq = "MVLSEGEWQLVLHVWAKVEADVAGHGQDILIRLFKSHPETLEKFDRVKHLKTEAEMKASEDLK" + \
          "KHGVTVLTALGAILKKKGHHEAELKPLAQSHATKHKIPIKYLEFISEAIIHVLHSRHPGNFGA" + \
          "DAQGAMNKALELFRKDIAAKYKELGYQG"

    # 1MYM is from 1997-12-31
    # 1MTJ is from 1995-09-15
    # They have the same sequence and resolution
    best = _pick_best_pdb_hit({'id': '1MYM', 'hit_type': 'STRUCTURE',
                               'hsps': [{'midline': seq, 'bitScore': 0}]},
                              {'id': '1MTJ', 'hit_type': 'STRUCTURE',
                               'hsps': [{'midline': seq, 'bitScore': 0}]})

    # Should pick the latest entry
    eq_(best ['id'].upper(), '1MYM')
