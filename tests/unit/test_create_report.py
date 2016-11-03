from nose.tools import ok_
from mock import patch

from hope.controllers.report import create_report


@patch('hope.controllers.report._create_report')
@patch('hope.storage.storage.find_one')
def test_lowercase_sequence(mock_find_one, mock_create_report):
    def check_case(sequence, position, mutant):
        ok_(sequence.isupper())
        return 'report id'

    mock_find_one.return_value = None
    mock_create_report.side_effect = check_case

    create_report('aewvfawlifgaergh', 4, 'c')

