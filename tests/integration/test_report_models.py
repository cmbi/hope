from nose.tools import ok_, eq_, raises

from hope.domain.factory import make_report, make_sequence
from hope.frontend.report.models import Report, Sequence
from hope.storage import storage


class TestReport(object):
    def setup(self):
        storage.uri = 'mongodb://hopeflask_mongo_1'
        storage.db_name = 'hope_test'
        storage.connect()

    def teardown(self):
        storage.remove('reports')
        storage.remove('sequences')
        storage.remove('features')

    def test_get_sequence(self):
        # Create test data
        raw_report = make_report(
            'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 10, 'P')
        report_id = storage.insert('reports', raw_report)

        raw_sequence = make_sequence(
            None, 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'user')
        raw_sequence['report_id'] = report_id
        sequence_id = storage.insert('sequences', raw_sequence)

        # Run test
        report = Report(report_id)
        sequence = report.get_sequence('user')

        assert sequence is not None
        eq_(sequence.id, sequence_id)

    def test_get_sequence_not_found(self):
        # Create test data
        raw_report = make_report(
            'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 10, 'P')
        report_id = storage.insert('reports', raw_report)

        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        raw_sequence['report_id'] = report_id
        storage.insert('sequences', raw_sequence)

        # Run test
        report = Report(report_id)
        sequence = report.get_sequence('user')

        eq_(sequence, None)

    def test_get_stills(self):
        # Create test data
        raw_report = make_report(
            'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 10, 'P')
        raw_report['stills'] = [
            "../../var/local/hope/yasara//106ALA_zoom.png",
            "../../var/local/hope/yasara//106ALA_zoom2.png",
            "../../var/local/hope/yasara//106ALA_overview_grey.png",
            "../../var/local/hope/yasara//106ALA_zoom3.png",
            "../../var/local/hope/yasara//106ALA_overview.png"
        ]
        report_id = storage.insert('reports', raw_report)

        # Run test
        report = Report(report_id)
        stills = report.get_stills()
        eq_(stills, {'zoom3.png': 'yasara/106ALA_zoom3.png',
                     'overview.png': 'yasara/106ALA_overview.png',
                     'grey.png': 'yasara/106ALA_overview_grey.png',
                     'zoom.png': 'yasara/106ALA_zoom.png',
                     'zoom2.png': 'yasara/106ALA_zoom2.png'})

    def test_get_movies(self):
        # Create test data
        raw_report = make_report(
            'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 10, 'P')
        raw_report['movies'] = [
            "../../var/local/hope/yasara//106ALA_morphing.gif",
            "../../var/local/hope/yasara//106ALA_turning.gif"
        ]
        report_id = storage.insert('reports', raw_report)

        # Run test
        report = Report(report_id)
        movies = report.get_movies()
        eq_(movies, {'morphing.gif': 'yasara/106ALA_morphing.gif',
                     'turning.gif': 'yasara/106ALA_turning.gif'})

    @raises(Exception)
    def test_get_sequence_not_unique(self):
        # Create test data
        raw_report = make_report(
            'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 10, 'P')
        report_id = storage.insert('reports', raw_report)

        raw_sequence1 = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'user')
        raw_sequence1['report_id'] = report_id
        storage.insert('sequences', raw_sequence1)

        raw_sequence2 = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'user')
        raw_sequence2['report_id'] = report_id
        storage.insert('sequences', raw_sequence2)

        # Run test
        report = Report(report_id)
        report.get_sequence('user')


class TestSequence(object):
    def setup(self):
        storage.uri = 'mongodb://hopeflask_mongo_1'
        storage.db_name = 'hope_test'
        storage.connect()

    def teardown(self):
        storage.remove('reports')
        storage.remove('sequences')
        storage.remove('features')

    def test_create_sequence(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)

        # Run test
        sequence = Sequence(str(sequence_id))

        # Check results
        eq_(len(sequence), 46)

    def test_get_residue(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)
        storage.insert('features', [
            {"pos_from": 8, "pos_to": 9, "sequence_id": sequence_id},
            {"pos_from": 9, "pos_to": 11, "sequence_id": sequence_id},
            {"pos_from": 10, "pos_to": 11, "sequence_id": sequence_id},
            {"pos_from": 9, "pos_to": 10, "sequence_id": sequence_id},
            {"beg": 8, "end": 9, "sequence_id": sequence_id},
            {"beg": 9, "end": 11, "sequence_id": sequence_id},
            {"beg": 10, "end": 11, "sequence_id": sequence_id},
            {"beg": 9, "end": 10, "sequence_id": sequence_id},
            {"position": 9, 'sequence_id': sequence_id},
            {"position": 10, 'sequence_id': sequence_id},
            {"position": 11, 'sequence_id': sequence_id},
        ])

        # Run test
        sequence = Sequence(str(sequence_id))
        residue = sequence.get_residue(10)

        # Check results
        eq_(residue.amino_acid.letter, 'R')
        eq_(len(residue.features), 6)

        # Get the residue again, nothing should have changed.
        residue = sequence.get_residue(10)
        eq_(residue.amino_acid.letter, 'R')
        eq_(len(residue.features), 6)

    @raises(ValueError)
    def test_get_residue_position_too_low(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)

        # Run test
        sequence = Sequence(sequence_id)
        sequence.get_residue(0)

    @raises(ValueError)
    def test_get_residue_position_too_high(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)

        # Run test
        sequence = Sequence(sequence_id)
        sequence.get_residue(47)


class TestResidue(object):
    def setup(self):
        storage.uri = 'mongodb://hopeflask_mongo_1'
        storage.db_name = 'hope_test'
        storage.connect()

    def teardown(self):
        storage.remove('reports')
        storage.remove('sequences')
        storage.remove('features')

    def test_has_feature(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)
        storage.insert('features', [
            {"position": 10, "type_": "INTERPRO", "sequence_id": sequence_id},
        ])

        # Run test
        sequence = Sequence(sequence_id)
        residue = sequence.get_residue(10)
        ok_(residue.has_feature("INTERPRO"))
        eq_(residue.has_feature("DOESNT_EXIST"), False)

    def test_get_features(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)
        storage.insert('features', [
            {"position": 10, "type_": "INTERPRO", "sequence_id": sequence_id},
            {"position": 10, "type_": "MUTAGEN", "sequence_id": sequence_id},
        ])

        # Run test
        sequence = Sequence(sequence_id)
        residue = sequence.get_residue(10)
        features = residue.get_features("INTERPRO")
        eq_(len(features), 1)
        eq_(features[0]['position'], 10)
        eq_(features[0]['type_'], "INTERPRO")
        eq_(features[0]['sequence_id'], sequence_id)

    def test_get_feature(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)
        storage.insert('features', [
            {"position": 10, "type_": "INTERPRO", "sequence_id": sequence_id},
        ])

        # Run test
        sequence = Sequence(sequence_id)
        residue = sequence.get_residue(10)
        feature = residue.get_feature("INTERPRO")
        eq_(feature['position'], 10)
        eq_(feature['type_'], "INTERPRO")
        eq_(feature['sequence_id'], sequence_id)

    def test_get_feature_not_found(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)
        storage.insert('features', [
            {"position": 10, "type_": "INTERPRO", "sequence_id": sequence_id},
        ])

        # Run test
        sequence = Sequence(sequence_id)
        residue = sequence.get_residue(10)
        feature = residue.get_feature("MUTAGEN")
        eq_(feature, None)

    @raises(Exception)
    def test_get_feature_not_unique(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)
        storage.insert('features', [
            {"position": 10, "type_": "INTERPRO", "sequence_id": sequence_id},
            {"position": 10, "type_": "INTERPRO", "sequence_id": sequence_id},
        ])

        # Run test
        sequence = Sequence(sequence_id)
        residue = sequence.get_residue(10)
        residue.get_feature("INTERPRO")

    def test_get_adjacent_feature(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)
        storage.insert('features', [
            {"position": 10, "type_": "INTERPRO", "sequence_id": sequence_id},
            {"position": 9, "type_": "INTERPRO", "sequence_id": sequence_id},
        ])

        # Run test
        sequence = Sequence(sequence_id)
        residue = sequence.get_residue(10)
        feature = residue.get_adjacent_feature("INTERPRO")
        eq_(feature['position'], 9)
        eq_(feature['type_'], 'INTERPRO')
        eq_(feature['sequence_id'], sequence_id)

    def test_get_adjacent_features(self):
        # Create test data
        raw_sequence = make_sequence(
            '1CRN', 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN', 'pdb')
        sequence_id = storage.insert('sequences', raw_sequence)
        storage.insert('features', [
            {"position": 11, "type_": "INTERPRO", "sequence_id": sequence_id},
            {"position": 10, "type_": "INTERPRO", "sequence_id": sequence_id},
            {"position": 9, "type_": "INTERPRO", "sequence_id": sequence_id},
        ])

        # Run test
        sequence = Sequence(sequence_id)
        residue = sequence.get_residue(10)
        features = residue.get_adjacent_features("INTERPRO")
        eq_(len(features), 2)
        eq_(features[0]['position'], 9)
        eq_(features[0]['type_'], 'INTERPRO')
        eq_(features[0]['sequence_id'], sequence_id)
        eq_(features[1]['position'], 11)
        eq_(features[1]['type_'], 'INTERPRO')
        eq_(features[1]['sequence_id'], sequence_id)
