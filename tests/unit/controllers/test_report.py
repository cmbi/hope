from unittest.mock import patch

from hope.controllers.report import create_report


@patch('hope.controllers.report._create_report')
@patch('hope.controllers.report.storage')
def test_run(mock_storage, mock_create_report):
    mock_storage.find_one.return_value = None
    mock_create_report.return_value = 'some_id'

    sequence = "AMEL\rKA\nMEL\vKA\fMEL\tKAME L       K"
    create_report(sequence, 10, 'P')

    mock_create_report.assert_called_with("AMELKAMELKAMELKAMELK", 10, 'P')

@patch('hope.controllers.report._create_report')
@patch('hope.controllers.report.storage')
def test_run_fasta(mock_storage, mock_create_report):
    mock_storage.find_one.return_value = None
    mock_create_report.return_value = 'some_id'

    fasta = ">amelk\nAMEL\rKA\nMEL\vKA\fMEL\tKAME L       K"
    create_report(fasta, 10, 'P')

    mock_create_report.assert_called_with("AMELKAMELKAMELKAMELK", 10, 'P')
