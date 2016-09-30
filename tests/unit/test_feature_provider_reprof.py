from unittest.mock import patch

from nose.tools import eq_

from hope.domain.features.providers.reprof import ReprofFeatureProvider
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.domain.features.providers.reprof.reprof')
def test_get_features(mock_reprof):
    test_data = [{'AA': 'T', 'No': 1, 'PHEL': 'L', 'Pbie': 'e'},
                 {'AA': 'T', 'No': 2, 'PHEL': 'L', 'Pbie': 'e'},
                 {'AA': 'I', 'No': 3, 'PHEL': 'E', 'Pbie': 'b'},
                 {'AA': 'V', 'No': 4, 'PHEL': 'E', 'Pbie': 'e'},
                 {'AA': 'A', 'No': 5, 'PHEL': 'L', 'Pbie': 'b'},
                 {'AA': 'F', 'No': 6, 'PHEL': 'L', 'Pbie': 'i'},
                 {'AA': 'N', 'No': 7, 'PHEL': 'L', 'Pbie': 'e'},
                 {'AA': 'N', 'No': 8, 'PHEL': 'H', 'Pbie': 'e'}]
    mock_reprof.get.return_value = test_data

    features = ReprofFeatureProvider.get_features('dummyseq')

    eq_(len(features), 11)
    eq_(features[7]['beg'], 1)
    eq_(features[7]['end'], 2)
    eq_(features[8]['beg'], 3)
    eq_(features[8]['end'], 4)
    eq_(features[9]['beg'], 5)
    eq_(features[9]['end'], 7)
    eq_(features[10]['beg'], 8)
    eq_(features[10]['end'], 8)
    eq_(len([f for f in features if f['type_'] == 'BURIED']), 2)
    eq_(len([f for f in features if f['type_'] == 'EXPOSED']), 5)
    eq_(len([f for f in features if f['source'] == 'reprof']), 11)
