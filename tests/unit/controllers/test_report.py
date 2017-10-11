from unittest.mock import patch
from nose.tools import assert_raises, ok_, eq_

from hope.controllers.report import create_report, report_showable


@patch('hope.controllers.report._create_report')
@patch('hope.controllers.report.storage')
def test_create_report(mock_storage, mock_create_report):
    mock_storage.find_one.return_value = None
    mock_create_report.return_value = 'some_id'

    sequence = "AMEL\rKA\nMEL\vKA\fMEL\tKAME L       K"
    create_report(sequence, 10, 'P', None, None, None)

    mock_create_report.assert_called_with("AMELKAMELKAMELKAMELK", 10, 'P', None, None, None)


@patch('hope.controllers.report._create_report')
@patch('hope.controllers.report.storage')
def test_create_report_fasta(mock_storage, mock_create_report):
    mock_storage.find_one.return_value = None
    mock_create_report.return_value = 'some_id'

    fasta = ">amelk\nAMEL\rKA\nMEL\vKA\fMEL\tKAME L       K"
    create_report(fasta, 10, 'P', None, None, None)

    mock_create_report.assert_called_with("AMELKAMELKAMELKAMELK", 10, 'P', None, None, None)


@patch('hope.controllers.report._create_report')
@patch('hope.storage.storage.find_one')
def test_lowercase_sequence(mock_find_one, mock_create_report):
    mock_find_one.return_value = None
    create_report('aewvfawlifgaergh', 4, 'c', None, None, None)
    mock_create_report.assert_called_with('AEWVFAWLIFGAERGH', 4, 'c', None, None, None)


def test_create_report_invalid_mutant():
    assert_raises(ValueError, create_report, 'AMELK', 2, '', None, None, None)
    assert_raises(ValueError, create_report, 'AMELK', 2, 'SER', None, None, None)
    assert_raises(ValueError, create_report, 'AMELK', 2, None, None, None, None)
    for invalid_aa in ['B', 'J', 'Z']:
        assert_raises(ValueError, create_report, 'AMELK', 2, invalid_aa, None, None, None)


def test_report_showable():
    eq_(report_showable([
        {'name': 'blast_pdb', 'status': 'SUCCESS'},
        {'name': 'get_esp_features', 'status': 'STARTED'},
        {'name': 'create_stills', 'status': 'SUCCESS'}
    ]), False)

    eq_(report_showable([
        {'name': 'blast_pdb', 'status': 'SUCCESS'},
        {'name': 'get_esp_features', 'status': 'SUCCESS'},
        {'name': 'create_stills', 'status': 'STARTED'}
    ]), True)

    eq_(report_showable([
        {'name': 'blast_pdb', 'status': 'SUCCESS'},
        {'name': 'get_esp_features', 'status': 'SUCCESS'},
        {'name': 'create_stills', 'status': 'FAILURE'}
    ]), True)
