from unittest.mock import patch, mock_open

from nose.tools import ok_

from hope.domain.stability_checker import is_structure_unstable
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.domain.stability_checker.os.path.exists')
@patch('hope.domain.stability_checker.open', mock_open(), create=True)
@patch('hope.domain.stability_checker.json.load')
@patch('hope.domain.stability_checker.yasara_script.run')
@patch('hope.domain.stability_checker.whatif')
def test_is_structure_unstable(mock_whatif, mock_yasara, mock_json,
                               mock_path_exists):
    mock_path_exists.return_value = True
    mock_yasara.return_value = ['test.json', 'test.pdb']
    mock_json.return_value = {
        'n_models': 2,
        'rmsd_avg': 10,
        'helix': 10,
        'helixpi': 10,
        'helix310': 10,
        'sheet': 10
    }

    check = is_structure_unstable('test_id')
    ok_(not check)

    mock_json.return_value = {
        'n_models': 2,
        'rmsd_avg': 10,
        'helix': 9,
        'helixpi': 0,
        'helix310': 0,
        'sheet': 0
    }

    check = is_structure_unstable('test_id')
    ok_(check)

    mock_json.return_value = {
        'n_models': 1,
        'rmsd_avg': 10,
        'helix': 9,
        'helixpi': 0,
        'helix310': 0,
        'sheet': 0
    }

    check = is_structure_unstable('test_id')
    ok_(not check)
