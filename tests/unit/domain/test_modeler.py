from unittest.mock import mock_open, patch

from nose.tools import eq_, ok_

from hope.domain.modeler import from_sequence


@patch('hope.domain.modeler.modeling_service.run')
def test_from_sequence_none(mock_hommod):
    mock_hommod.return_value = None
    ok_(not from_sequence('sequence', 1))


@patch('hope.domain.modeler.modeling_service.run')
def test_from_sequence_none(mock_hommod):
    test_model = {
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
    mock_hommod.return_value = test_model

    seq = 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
    result = from_sequence(seq, 10, '1EJG')
    eq_(result, test_model)
