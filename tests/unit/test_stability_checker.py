from mock import patch
from nose.tools import ok_

from hope.domain.stability_checker import is_structure_unstable
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.domain.stability_checker.yasara_script.run')
@patch('hope.domain.stability_checker.whatif')
def test_is_structure_unstable(mock_whatif, mock_yasara):
    mock_yasara.return_value = {
        'n_models': 2,
        'rmsd_avg': 10,
        'helix': 0.1,
        'helixpi': 0.1,
        'helix310': 0.1,
        'sheet': 0.1
    }

    check = is_structure_unstable('test_id')
    ok_(not check)

    mock_yasara.return_value = {
        'n_models': 2,
        'rmsd_avg': 10,
        'helix': 0.09,
        'helixpi': 0,
        'helix310': 0,
        'sheet': 0
    }

    check = is_structure_unstable('test_id')
    ok_(check)

    mock_yasara.return_value = {
        'n_models': 1,
        'rmsd_avg': 10,
        'helix': 0.09,
        'helixpi': 0,
        'helix310': 0,
        'sheet': 0
    }

    check = is_structure_unstable('test_id')
    ok_(not check)
