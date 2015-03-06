from mock import patch
from nose.tools import eq_, with_setup

from hope.tasks import blast_pdb, blast_swissprot_uniprot, get_hssp_features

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


@patch('hope.tasks.align_features')
@patch('hope.tasks.Gateway')
@patch('hope.tasks.UserSequenceProvider')
@patch('hope.tasks.WhatifSequenceProvider')
@patch('hope.tasks.HsspFeatureProvider')
@with_setup(setup, teardown)
def test_get_hssp_features(mock_hssp_fp, mock_whatif_sp, mock_user_sp,
                           mock_gateway, mock_align_features):
    mock_whatif_sp.get_sequence.return_value = 'fake-sequence'

    get_hssp_features(('2RHW', 'pdb'), 'fake-report-id')

    mock_whatif_sp.get_sequence.assert_called_with('2RHW')
    mock_hssp_fp.get_features.assert_called_with('pdb_id', '2RHW')

    mock_whatif_sp.reset_mock()
    mock_hssp_fp.reset_mock()

    get_hssp_features(('fake-whatif-id', 'yasara'), 'fake-report-id')

    mock_whatif_sp.get_sequence.assert_called_with('fake-whatif-id')
    mock_hssp_fp.get_features.assert_called_with('sequence', 'fake-sequence')
