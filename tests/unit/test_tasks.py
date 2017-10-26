from unittest.mock import call, mock_open, patch

from nose.tools import eq_, with_setup

from hope.factory import create_app, create_celery_app

from hope.services.helpers.cache import cache_manager as cm

from hope.services.types import ServiceError

from hope.services.whatif import whatif

from hope.settings import WHATIF_URL


def do_nothing(*args, **kwargs):
    pass


@patch('hope.storage.storage')
def setup(mock_storage):

    mock_storage.connect.side_effect = do_nothing

    flask_app = create_app({'TESTING': True,
                            'CELERY_ALWAYS_EAGER': True})
    create_celery_app(flask_app)

    cm.disable()

    whatif.url = WHATIF_URL


def teardown():
    cm.enable()


@patch('hope.storage.storage.find_one')
@patch('hope.tasks.mrs_blast')
@patch('hope.tasks.select_best_pdb')
@with_setup(setup, teardown)
def test_blast_pdb_best_is_none(mock_select_best_pdb, mock_mrs_blast,
                                mock_find_one):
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
    mock_find_one.return_value = None
    mock_select_best_pdb.return_value = None
    position = 8
    from hope.tasks import blast_pdb
    result = blast_pdb('fake-id', 'fake-seq', position)
    eq_(result, None)


@patch('hope.tasks.storage.update')
@patch('hope.storage.storage.find_one')
@patch('hope.tasks.Gateway')
@patch('hope.tasks.mrs_blast')
@patch('hope.tasks.select_best_pdb')
@with_setup(setup, teardown)
def test_blast_pdb_hope_finds_structure(mock_select_best_pdb,
                                        mock_mrs_blast, mock_gateway,
                                        mock_find_one, mock_update):
    mock_mrs_blast.blast.return_value = {
        'hits': [{
            'id': '1CRN',
            'sequenceId': 'A',
            'hsps': [{
                'queryStart': 1,
                'bitScore': 105.0,
                'queryAlignment': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
                'identity': 46,
                'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
            }],
        }],
    }
    mock_select_best_pdb.return_value = {
        'id': '1CRN',
        'hit_type': 'STRUCTURE',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 105.0,
            'queryAlignment': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 46,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
        }],
    }

    mock_find_one.return_value = None

    test_sequence = 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
    test_position = 10

    from hope.tasks import blast_pdb
    blast_pdb('test-report-id', test_sequence, test_position)

    mock_gateway.insert_sequence.assert_called_with(
        '1CRN', 'pdb', 'test-report-id')
    mock_update.assert_called_with(
        'reports',
        { '_id': 'test-report-id' },
        { '$set': { 'structure': { 'ac_code': '1CRN', 'chain': 'A' } } }
    )


@patch('hope.tasks.storage.update')
@patch('hope.storage.storage.find_one')
@patch('hope.tasks.Gateway')
@patch('hope.tasks.mrs_blast')
@patch('hope.tasks.select_best_pdb')
@with_setup(setup, teardown)
def test_blast_pdb_hope_finds_template(mock_select_best_pdb,
                                       mock_mrs_blast, mock_gateway,
                                       mock_find_one, mock_update):
    mock_mrs_blast.blast.return_value = {
        'hits': [{
            'id': '1CRN',
            'sequenceId': 'A',
            'hsps': [{
                'queryStart': 1,
                'bitScore': 105.0,
                'queryAlignment': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
                'identity': 46,
                'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
            }],
        }],
    }
    mock_select_best_pdb.return_value = {
        'id': '1CRN',
        'hit_type': 'TEMPLATE',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 105.0,
            'queryAlignment': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 46,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
        }],
    }
    mock_find_one.return_value = None

    test_sequence = 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
    test_position = 10

    from hope.tasks import blast_pdb
    blast_pdb('test-report-id', test_sequence, test_position)

    mock_gateway.insert_sequence.assert_called_with(
        '1CRN', 'pdb', 'test-report-id')
    mock_update.assert_called_with(
        'reports', { '_id': 'test-report-id' }, {
            '$set': {
                'structure': None,
                'model': {
                    'file_path': None,
                    'template': {
                        'ac_code': '1CRN',
                        'chain': 'A',
                        'identity': 46,
                        'required_identity': 43.75196979346077
                    }
                }
            }
        }
    )

@patch('hope.tasks.storage.update')
@patch('hope.storage.storage.find_one')
@patch('hope.tasks.Gateway')
@patch('hope.tasks.mrs_blast')
@patch('hope.tasks.select_best_pdb')
@with_setup(setup, teardown)
def test_blast_pdb_hope_no_model_nor_template(mock_select_best_pdb,
                                              mock_mrs_blast, mock_gateway,
                                              mock_find_one, mock_update):
    mock_mrs_blast.blast.return_value = {
        'hits': [{
            'id': '1CRN',
            'sequenceId': 'A',
            'hsps': [{
                'queryStart': 1,
                'bitScore': 105.0,
                'queryAlignment': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
                'identity': 46,
                'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
            }],
        }],
    }
    mock_select_best_pdb.return_value = None
    mock_find_one.return_value = None

    test_sequence = 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
    test_position = 10

    from hope.tasks import blast_pdb
    blast_pdb('test-report-id', test_sequence, test_position)

    mock_gateway.insert_sequence.assert_not_called()
    mock_update.assert_called_with(
        'reports', { '_id': 'test-report-id' }, {
            '$set': {
                'structure': None,
                'model': None
            }
        }
    )


@patch('hope.tasks.mrs_blast')
@patch('hope.tasks.select_best_swissprot')
@patch('hope.tasks.select_best_uniprot')
@patch('hope.storage.storage.find_one')
@with_setup(setup, teardown)
def test_blast_swissprot_uniprot_best_is_none(mock_find_one,
                                              mock_select_best_uniprot,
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
    mock_find_one.return_value = {'best_blast_su': None}
    mock_select_best_swissprot.return_value = None
    mock_select_best_uniprot.return_value = None
    position = 8
    from hope.tasks import blast_swissprot_uniprot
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
    mock_storage.find_one.return_value = {'structure': {'chain': 'A'}}

    from hope.tasks import get_hssp_features
    get_hssp_features(('2RHW', 'pdb'), 'fake-report-id')

    mock_whatif_sp.get_sequence.assert_called_with('2RHW', 'A')
    mock_hssp_fp.get_features.assert_called_with('pdb_id', 'hssp_stockholm', '2RHW')

    mock_whatif_sp.reset_mock()
    mock_hssp_fp.reset_mock()

    get_hssp_features(('fake-whatif-id', 'yasara'), 'fake-report-id')

    mock_whatif_sp.get_sequence.assert_called_with('fake-whatif-id')
    mock_hssp_fp.get_features.assert_called_with('sequence', 'hg_hssp', 'fake-sequence')


@patch('hope.tasks.align_features')
@patch('hope.tasks.Gateway')
@patch('hope.tasks.UserSequenceProvider')
@patch('hope.tasks.WhatifSequenceProvider')
@patch('hope.tasks.WhatifFeatureProvider')
@with_setup(setup, teardown)
def test_get_structure_features(mock_whatif_fp, mock_whatif_sp, mock_user_sp,
                                mock_gateway, mock_align_features):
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

    from hope.tasks import get_structure_features
    get_structure_features(test_blast_hit, 'fake-report-id', test_sequence, 39)

    mock_gateway.insert_features.assert_has_calls([
        call(test_features, 'pdb', 'fake-report-id'),
    ])


@patch('hope.tasks.storage')
@patch('hope.tasks.modeler')
@with_setup(setup, teardown)
def test_get_structure_features_template_no_model(mock_modeler, mock_storage):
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
    mock_modeler.from_sequence.return_value = None
    mock_storage.find_one.return_value = None

    from hope.tasks import get_structure_features
    result = get_structure_features(test_blast_hit, 'test-report-id',
                                    test_sequence, 39)
    eq_(result, (None, None))
    mock_modeler.from_sequence.assert_called_with(test_sequence, 39, '2Z0Z_A')
    mock_storage.update.assert_called_with(
        'reports', { '_id': 'test-report-id' }, {
            '$set': {
                'model': None
            }
        }
    )


@patch('hope.tasks.storage')
@patch('hope.tasks.modeler')
@with_setup(setup, teardown)
def test_get_structure_features_templates_failed_model(mock_modeler, mock_storage):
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
    err_message = "this is a test"
    mock_modeler.from_sequence.side_effect = ServiceError(err_message)
    mock_storage.find_one.return_value = None

    from hope.tasks import get_structure_features
    result = get_structure_features(test_blast_hit, 'test-report-id',
                                    test_sequence, 39)
    eq_(result, (None, None))
    mock_modeler.from_sequence.assert_called_with(test_sequence, 39, '2Z0Z_A')
    mock_storage.update.assert_called_with(
        'reports', { '_id': 'test-report-id' }, {
            '$set': {
                'model.error': err_message
            }
        }
    )


@patch('hope.services.whatif.whatif.call')
@patch('hope.tasks.modeler')
@patch('hope.tasks.storage')
@with_setup(setup, teardown)
def test_get_structure_features_unlinked_file(mock_storage,
                                              mock_modeler,
                                              mock_whatif_call):
    mock_modeler.from_sequence.return_value = {
        'file_path': '/var/local/hope/hommod/12345.pdb',
        'metadata': {
            'alignment': {
                '1ejg_A': 'TTCCPSIVARSNFNVCRLPGTPEALCATYTGCIIIPGATCPGDYAN',
                 'target': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
            },
            'targets': {
                'A': 'c6a0deb5-0c4f-6961-9d19-3f0fde0517c2'
            },
            'template': '1ejg_A'
        }
    }

    mock_storage.update.return_value = None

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
                 " EC: 2.3.1.128"
    }
    test_sequence = "MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRFLSRAPVAPTEEA" + \
                    "LRAHLEGLLGEPGRVNWAILFGKEVAGRISVIAPEPEHAKLELGTMLFK" + \
                    "PFWGSPANKEAKYLLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAV" + \
                    "REGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEARLYGASGNP"

    global uploads
    uploads = 0
    def fake_call(method, *args, **kwargs):
        if method == 'UploadPDB':
            global uploads
            uploads += 1
            return 'test-model-id'
        else:
            raise ServiceError('Could not link file')
    mock_whatif_call.side_effect = fake_call
    mock_whatif_call.__name__ = 'whatif_call'
    mock_whatif_call.__module__ == 'test.unit.test_tasks'

    from hope.tasks import get_structure_features
    with patch('hope.tasks.open', mock_open(read_data='model-content')):
        get_structure_features(test_blast_hit, 'test-report-id',
                               test_sequence, 39)
        get_structure_features(test_blast_hit, 'test-report-id',
                               test_sequence, 39)

    eq_(uploads, 2)


@patch('hope.tasks.WhatifFeatureProvider')
@patch('hope.tasks.Gateway')
@patch('hope.tasks.whatif')
@patch('hope.tasks.storage')
@patch('hope.tasks.modeler')
@with_setup(setup, teardown)
def test_get_structure_features_template_created_model(mock_modeler,
                                                       mock_storage,
                                                       mock_whatif,
                                                       mock_gateway,
                                                       mock_whatif_fp):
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
    mock_modeler.from_sequence.return_value = {
        'file_path': '/var/local/hope/hommod/12345.pdb',
        'metadata': {
            'alignment': {
                '1ejg_A': 'TTCCPSIVARSNFNVCRLPGTPEALCATYTGCIIIPGATCPGDYAN',
                 'target': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
            },
            'targets': {
                'A': 'c6a0deb5-0c4f-6961-9d19-3f0fde0517c2'
            },
            'template': '1ejg_A'
        }
    }
    mock_storage.find_one.return_value = None

    mock_whatif.call.return_value = '12345-678890-abcdef'
    mock_whatif_fp.get_features.return_value = []

    from hope.tasks import get_structure_features
    with patch('hope.tasks.open', mock_open(read_data='model-content')):
        result = get_structure_features(test_blast_hit, 'test-report-id',
                                        test_sequence, 39)

    eq_(result, (None, None))
    mock_modeler.from_sequence.assert_called_with(test_sequence, 39, '2Z0Z_A')
    mock_storage.update.assert_called_with(
        'reports', { '_id': 'test-report-id' }, {
            '$set': {
                'model.file_path': '/var/local/hope/hommod/12345.pdb'
            }
        }
    )
