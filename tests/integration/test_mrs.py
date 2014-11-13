from nose.tools import eq_, ok_, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.mrs import (MrsBlastService, MrsClustalService,
                               MrsSearchService)


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_mrs_blast():
    from hope.default_settings import MRS_BLAST_URL

    mrs_blast_service = MrsBlastService(MRS_BLAST_URL)
    blast_result = mrs_blast_service.blast(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN", "pdb")

    ok_(len(blast_result) > 0)


@with_setup(setup, teardown)
def test_mrs_search_get_entry():
    from hope.default_settings import MRS_SEARCH_URL

    mrs_search_service = MrsSearchService(MRS_SEARCH_URL)
    result = mrs_search_service.call("GetEntry", "pdbfinder2", "1CRN")

    ok_("PLANT PROTEIN" in result)


@with_setup(setup, teardown)
def test_mrs_clustal_clustalw():
    from hope.default_settings import MRS_CLUSTAL_URL

    mrs_clustal_service = MrsClustalService(MRS_CLUSTAL_URL)
    res = mrs_clustal_service.clustalw(
        'ClustalW',
        [{'id': 'test1',
         'sequence': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'},
         {'id': 'test2',
         'sequence': 'TTCPSIVARSNVCRLPPPPEAICATYTGCIIIPGATCPGDYANAAA'}],
        5, 2.5)
    eq_(res[0]['id'], 'test1')
    eq_(res[1]['id'], 'test2')
    eq_(res[0]['sequence'], 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN---')
    eq_(res[1]['sequence'], 'TT-CPSIVARS--NVCRLPPPPEAICATYTGCIIIPGATCPGDYANAAA')
