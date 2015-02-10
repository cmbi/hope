from mock import patch
from nose.tools import eq_, with_setup

from hope.tasks import blast_pdb, blast_swissprot_uniprot

from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.tasks.mrs_blast')
@patch('hope.tasks.select_best_pdb')
@with_setup(setup, teardown)
def test_blast_pdb_best_is_none(mock_select_best_pdb, mock_mrs_blast):
    """
    Tests that when select_best_pdb returns None, that blast_pdb also returns
    None.
    """
    mock_mrs_blast.blast.return_value = {
        'hits': [
            {
                'id': '1CCM',
                'hit_type': 'TEMPLATE',
                'sequenceId': 'A',
                'hsps': [{
                    'queryStart': 1,
                    'bitScore': 104.0,
                    'queryAlignment':
                    'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
                    'identity': 45,
                    'midline': 'TTCCPSIVARSNFNVCRLPGTPEA+CATYTGCIIIPGATCPGDYAN'}
                ],
            }
        ],
    }
    mock_select_best_pdb.return_value = None
    position = 10
    result = blast_pdb('fake-id', 'fake-seq', position)
    eq_(result, None)


@patch('hope.tasks.mrs_blast')
@patch('hope.tasks.select_best_swissprot')
@patch('hope.tasks.select_best_uniprot')
@with_setup(setup, teardown)
def test_blast_swissprot_uniprot_best_is_none(mock_select_best_uniprot,
                                              mock_select_best_swissprot,
                                              mock_mrs_blast):
    """
    Tests that when select_best_swissprot returns None, that
    blast_swissprot_uniprot also returns None.
    """
    mock_mrs_blast.blast.return_value = {
        'hits': [
            {
                'id': '1CCM',
                'hit_type': 'TEMPLATE',
                'sequenceId': 'A',
                'hsps': [{
                    'queryStart': 1,
                    'bitScore': 104.0,
                    'queryAlignment':
                    'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
                    'identity': 45,
                    'midline': 'TTCCPSIVARSNFNVCRLPGTPEA+CATYTGCIIIPGATCPGDYAN'}
                ],
            }
        ],
    }
    mock_select_best_swissprot.return_value = None
    mock_select_best_uniprot.return_value = None
    position = 10
    result = blast_swissprot_uniprot('fake-id', 'fake-seq', position)
    eq_(result, None)
