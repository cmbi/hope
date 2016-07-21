from mock import patch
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
    test_data = [{u'AA': u'T', u'No': 1, u'PHEL': u'L', u'Pbie': u'e'},
                 {u'AA': u'T', u'No': 2, u'PHEL': u'L', u'Pbie': u'e'},
                 {u'AA': u'I', u'No': 3, u'PHEL': u'E', u'Pbie': u'b'},
                 {u'AA': u'V', u'No': 4, u'PHEL': u'E', u'Pbie': u'e'},
                 {u'AA': u'A', u'No': 5, u'PHEL': u'L', u'Pbie': u'b'},
                 {u'AA': u'F', u'No': 6, u'PHEL': u'L', u'Pbie': u'i'},
                 {u'AA': u'N', u'No': 7, u'PHEL': u'L', u'Pbie': u'e'},
                 {u'AA': u'N', u'No': 8, u'PHEL': u'H', u'Pbie': u'e'}]
    mock_reprof.get.return_value = test_data

    features = ReprofFeatureProvider.get_features('dummyseq')

    eq_(len(features), 11)
    eq_(features[7].pos_beg, 1)
    eq_(features[7].pos_end, 2)
    eq_(features[8].pos_beg, 3)
    eq_(features[8].pos_end, 4)
    eq_(features[9].pos_beg, 5)
    eq_(features[9].pos_end, 7)
    eq_(features[10].pos_beg, 8)
    eq_(features[10].pos_end, 8)
    eq_(len(filter(lambda f: f.feature_type == 'BURIED', features)), 2)
    eq_(len(filter(lambda f: f.feature_type == 'EXPOSED', features)), 5)
    eq_(len(filter(lambda f: f.source == 'reprof', features)), 11)
