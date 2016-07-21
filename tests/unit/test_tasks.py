from mock import call, patch
from mongoengine import connect
from nose.tools import eq_, with_setup

from hope.tasks import (blast_pdb, blast_swissprot_uniprot, get_hssp_features,
                        get_structure_features)

from hope.services.helpers.cache import cache_manager as cm

from hope.models.blast_hit import BlastHit, HitType
from hope.models.job import Job
from hope.models.mutation import Mutation
from hope.models.amino_acid import AminoAcidFactory


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })
    connect('mongoenginetest', host='mongomock://localhost', alias='default')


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
@patch('hope.tasks.storage')
@patch('hope.tasks.ObjectId')
@patch('hope.tasks.UserSequenceProvider')
@patch('hope.tasks.WhatifSequenceProvider')
@patch('hope.tasks.HsspFeatureProvider')
@with_setup(setup, teardown)
def test_get_hssp_features(mock_hssp_fp, mock_whatif_sp, mock_user_sp,
                           mock_object_id, mock_storage, mock_gateway,
                           mock_align_features):
    mock_whatif_sp.get_sequence.return_value = 'fake-sequence'
    mock_storage.find_one.return_value = {'best_blast_pdb': {'sequenceId': 'A'}}

    mutation = Mutation(position=39, sequence='AMELK',
                        mutant=AminoAcidFactory.make_from_letter('P'))
    mutation.save()
    hit = BlastHit(databank='pdb', ac_code='12345',
                   hit_type=HitType.STRUCTURE.value, sequence_id='A')
    hit.save()
    job = Job(mutation=mutation, workflow_id='')
    job.blast_hit_pdb = hit
    job.save()

    get_hssp_features(('2RHW', 'pdb'), job.id)

    mock_whatif_sp.get_sequence.assert_called_with('2RHW', 'A')
    mock_hssp_fp.get_features.assert_called_with('pdb_id', '2RHW')

    mock_whatif_sp.reset_mock()
    mock_hssp_fp.reset_mock()

    get_hssp_features(('fake-whatif-id', 'yasara'), job.id)

    mock_whatif_sp.get_sequence.assert_called_with('fake-whatif-id')
    mock_hssp_fp.get_features.assert_called_with('sequence', 'fake-sequence')


@patch('hope.tasks.align_features')
@patch('hope.tasks.UserSequenceProvider')
@patch('hope.tasks.WhatifSequenceProvider')
@patch('hope.tasks.WhatifFeatureProvider')
@with_setup(setup, teardown)
def test_get_structure_features(mock_whatif_fp, mock_whatif_sp, mock_user_sp,
                                mock_align_features):
    test_blast_hit = {
        "hit_type": "STRUCTURE",
        "sequenceId": "A",
        "hsps": [
            {
                "queryStart": 1, "bitScore": 394,
                "positive": 194, "subjectStart": 1,
                "subjectLength": 194, "score": 1011,
                "gaps": 0, "expect": 9.158872112842061e-110,
                "midline": "MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRF" +
                           "LSRAPVAPTEEALRAHLEGLLGEPGRVNWAILFGKEV" +
                           "AGRISVIAPEPEHAKLELGTMLFKPFWGSPANKEAKY" +
                           "LLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAVR" +
                           "EGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEA" +
                           "RLYGASGNP",
                "queryAlignment": "MWAFPERFEGRHVRLEPLALAHLPAFLRHY" +
                                  "DPEVYRFLSRAPVAPTEEALRAHLEGLLGE" +
                                  "PGRVNWAILFGKEVAGRISVIAPEPEHAKL" +
                                  "ELGTMLFKPFWGSPANKEAKYLLLRHAFEV" +
                                  "LRAERVQFKVDLRNERSQRALEALGAVREG" +
                                  "VLRKNRRLPDGAFRDDVVYSVLKEEWPGVK" +
                                  "ARLEARLYGASGNP",
                "identity": 194,
                "subjectAlignment": "MWAFPERFEGRHVRLEPLALAHLPAFLR" +
                                    "HYDPEVYRFLSRAPVAPTEEALRAHLEG" +
                                    "LLGEPGRVNWAILFGKEVAGRISVIAPE" +
                                    "PEHAKLELGTMLFKPFWGSPANKEAKYL" +
                                    "LLRHAFEVLRAERVQFKVDLRNERSQRA" +
                                    "LEALGAVREGVLRKNRRLPDGAFRDDVV" +
                                    "YSVLKEEWPGVKARLEARLYGASGNP"
                }
            ],
        "id": "2Z0Z",
        "title": "gnl|pdb|2Z0Z|A crystal structure of putative" +
                 " acetyltransferase (TRANSFERASE 07-MAY-07 2Z0Z );" +
                 " putative uncharacterized protein ttha1799;" +
                 " EC: 2.3.1.128"}
    test_sequence = "MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRFLSRAPVAPTEEA" + \
                    "LRAHLEGLLGEPGRVNWAILFGKEVAGRISVIAPEPEHAKLELGTMLFK" + \
                    "PFWGSPANKEAKYLLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAV" + \
                    "REGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEARLYGASGNP"

    test_features = [
        {'note': 'N', 'pos_from': 39, 'pos_to': 196,
         'score': 2.8601, 'source': 'whatif',
         'type_': 'BACKBONE_HYDROGEN_BOND'},
        {'note': 'O1', 'pos_from': 196, 'pos_to': 39,
         'score': 2.8601, 'source': 'whatif',
         'type_': 'HYDROGEN_BOND'}
    ]
    mock_whatif_fp.get_features.return_value = test_features
    mock_whatif_sp.get_sequence.return_value = 'MWAFPERFEGRHVRLEPLALAHLPAF' + \
                                               'LRHYDPEVYRFLSRAPVAPTEEALRA' + \
                                               'HLEGLLGEPGRVNWAILFGKEVAGRI' + \
                                               'SVIAPEPEHAKLELGTMLFKPFWGSP' + \
                                               'ANKEAKYLLLRHAFEVLRAERVQFKV' + \
                                               'DLRNERSQRALEALGAVREGVLRKNR' + \
                                               'RLPDGAFRDDVVYSVLKEEWPGVKAR' +\
                                               'LEARLYGASGNP'

    mutation = Mutation(position=39, sequence=test_sequence,
                        mutant=AminoAcidFactory.make_from_letter('P'))
    mutation.save()
    job = Job(mutation=mutation, workflow_id='')
    job.save()

    get_structure_features(test_blast_hit, job.id, test_sequence, 39)


@patch('hope.tasks.modeler.from_sequence')
@patch('hope.tasks.Gateway')
@with_setup(setup, teardown)
def test_get_structure_features_empty_model(mock_gateway, mock_modeler):

    from hope.services.whatif import whatif
    from hope.default_settings import WHATIF_URL

    whatif.url = WHATIF_URL

    mock_modeler.return_value = None

    test_blast_hit = {
        "hit_type": "TEMPLATE",
        "sequenceId": "A",
        "hsps": [
            {
                "queryStart": 1, "bitScore": 394,
                "positive": 194, "subjectStart": 1,
                "subjectLength": 194, "score": 1011,
                "gaps": 0, "expect": 9.158872112842061e-110,
                "midline": "MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRF" +
                           "LSRAPVAPTEEALRAHLEGLLGEPGRVNWAILFGKEV" +
                           "AGRISVIAPEPEHAKLELGTMLFKPFWGSPANKEAKY" +
                           "LLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAVR" +
                           "EGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEA" +
                           "RLYGASGNP",
                "queryAlignment": "MWAFPERFEGRHVRLEPLALAHLPAFLRHY" +
                                  "DPEVYRFLSRAPVAPTEEALRAHLEGLLGE" +
                                  "PGRVNWAILFGKEVAGRISVIAPEPEHAKL" +
                                  "ELGTMLFKPFWGSPANKEAKYLLLRHAFEV" +
                                  "LRAERVQFKVDLRNERSQRALEALGAVREG" +
                                  "VLRKNRRLPDGAFRDDVVYSVLKEEWPGVK" +
                                  "ARLEARLYGASGNP",
                "identity": 194,
                "subjectAlignment": "MWAFPERFEGRHVRLEPLALAHLPAFLR" +
                                    "HYDPEVYRFLSRAPVAPTEEALRAHLEG" +
                                    "LLGEPGRVNWAILFGKEVAGRISVIAPE" +
                                    "PEHAKLELGTMLFKPFWGSPANKEAKYL" +
                                    "LLRHAFEVLRAERVQFKVDLRNERSQRA" +
                                    "LEALGAVREGVLRKNRRLPDGAFRDDVV" +
                                    "YSVLKEEWPGVKARLEARLYGASGNP"
                }
            ],
        "id": "2Z0Z",
        "title": "gnl|pdb|2Z0Z|A crystal structure of putative" +
                 " acetyltransferase (TRANSFERASE 07-MAY-07 2Z0Z );" +
                 " putative uncharacterized protein ttha1799;" +
                 " EC: 2.3.1.128"}
    test_sequence = "MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRFLSRAPVAPTEEA" + \
                    "LRAHLEGLLGEPGRVNWAILFGKEVAGRISVIAPEPEHAKLELGTMLFK" + \
                    "PFWGSPANKEAKYLLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAV" + \
                    "REGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEARLYGASGNP"
    eq_(None, get_structure_features(test_blast_hit, 'fake-report-id',
                                     test_sequence, 39))
