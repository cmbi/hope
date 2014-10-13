from nose.tools import ok_, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.mrs import MrsBlastService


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
