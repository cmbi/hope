from unittest.mock import patch

from nose.tools import ok_

from hope.domain.modeler import from_sequence


@patch('hope.domain.modeler.modeling_service.run')
def test_from_sequence_none(mock_run):
    mock_run.return_value = None
    ok_(not from_sequence('sequence', 1))
