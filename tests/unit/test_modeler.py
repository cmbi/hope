from unittest.mock import mock_open, patch

from nose.tools import eq_, ok_

from hope.domain.modeler import from_sequence


@patch('hope.domain.modeler.modeling_service.run')
def test_from_sequence_none(mock_hommod):
    mock_hommod.return_value = None
    ok_(not from_sequence('sequence', 1))


@patch('hope.domain.modeler.modeling_service.run')
@patch('hope.domain.modeler.whatif.call')
def test_from_sequence_none(mock_whatif, mock_hommod):
    mock_whatif.return_value = 'test_ac_code'
    mock_hommod.return_value = {
        'file_path': '/var/local/hope/hommod/4d90fb0c-5846-4fa8-bd8f-391df6f34276.pdb',
        'metadata': {
            'alignment': {
                '1ejg_A': 'TTCCPSIVARSNFNVCRLPGTPEALCATYTGCIIIPGATCPGDYAN',
                'target': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
            },
            'targets': {'A': 'c6a0deb5-0c4f-6961-9d19-3f0fde0517c2'},
            'template': '1ejg_A'
        }
    }

    seq = 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
    with patch('hope.domain.modeler.open', mock_open(read_data='model_data')) as m:
        result = from_sequence(seq, 10, '1EJG')
    eq_(result['ac_code'], 'test_ac_code')
