from mock import patch
from nose.tools import eq_, with_setup

from hope.domain.features.providers.kmad import KmadFeatureProvider
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.domain.features.providers.kmad.KmadFeatureProvider._get_disorder_features')
@patch('hope.domain.features.providers.kmad.KmadFeatureProvider._get_ptms')
@patch('hope.domain.features.providers.kmad.KmadFeatureProvider._get_motifs')
@with_setup(setup, teardown)
def test_get_features(mock_get_motifs, mock_get_ptms, mock_get_disorder):
    mock_get_ptms.return_value = ['ptm1', 'ptm2']
    mock_get_motifs.return_value = ['motif1', 'motif2']
    expected = ['ptm1', 'ptm2', 'motif1', 'motif2']
    eq_(expected,
        KmadFeatureProvider.get_features("sequence", "1", "A"))
    mock_get_ptms.assert_called_once_with("sequence", "1", "A")
    mock_get_motifs.assert_called_once_with("sequence", "1", "A")


@patch('hope.domain.features.providers.kmad.kmad.create')
def test_get_ptms(mock_kmad_create):
    mock_kmad_create.return_value = {
        'residues': [
            {
                'position': 1,
                'ptms': {
                    'ptm1': {'wild': '4', 'mutant': '0'},
                    'ptm2': {'wild': '3', 'mutant': '0'}
                }
            }
        ]
    }

    expected = [
        {'name': 'ptm2', 'type_': 'PTM', 'source': 'kmad', 'wild_status': '3',
         'mutant_status': '0', 'position': 1, 'description': ''},
        {'name': 'ptm1', 'type_': 'PTM', 'source': 'kmad', 'wild_status': '4',
         'mutant_status': '0', 'position': 1, 'description': ''}
    ]

    features = KmadFeatureProvider._get_ptms("sequence", 1, "A")

    eq_(features[0].name, 'ptm2')
    eq_(features[0].feature_type, 'PTM')
    eq_(features[0].source, 'kmad')
    eq_(features[0].wild_status, '3')
    eq_(features[0].mutant_status, '0')
    eq_(features[0].position, 1)
    eq_(features[0].description, '')
    eq_(features[1].name, 'ptm1')
    eq_(features[1].feature_type, 'PTM')
    eq_(features[1].source, 'kmad')
    eq_(features[1].wild_status, '4')
    eq_(features[1].mutant_status, '0')
    eq_(features[1].position, 1)
    eq_(features[1].description, '')


@patch('hope.domain.features.providers.kmad.kmad.create')
def test_get_motifs(mock_kmad_create):
    mock_kmad_create.return_value = {
        'position': 1,
        'motifs': {
            'motif1': {'wild': '4', 'mutant': '0', 'class': 'm1',
                       'probability': 1, 'start': 1, 'end': 3},
            'motif2': {'wild': '3', 'mutant': '0', 'class': 'm2',
                       'probability': 0.74, 'start': 1, 'end': 2}
        }
    }

    expected = [
        {'name': 'motif1', 'type_': 'SLIM', 'source': 'kmad',
         'wild_status': '4', 'mutant_status': '0', 'beg': 1, 'end': 3,
         'probability': 1, 'class': 'm1'},
        {'name': 'motif2', 'type_': 'SLIM', 'source': 'kmad',
         'wild_status': '3', 'mutant_status': '0', 'beg': 1,
         'end': 2,
         'probability': 0.74, 'class': 'm2'}
    ]

    features = KmadFeatureProvider._get_motifs("sequence", 1, "A")

    eq_(features[0].name, 'motif1')
    eq_(features[0].feature_type, 'SLIM')
    eq_(features[0].source, 'kmad')
    eq_(features[0].wild_status, '4')
    eq_(features[0].mutant_status, '0')
    eq_(features[0].pos_beg, 1)
    eq_(features[0].pos_end, 3)
    eq_(features[0].probability, 1)
    eq_(features[0].motif_class, 'm1')
    eq_(features[1].name, 'motif2')
    eq_(features[1].feature_type, 'SLIM')
    eq_(features[1].source, 'kmad')
    eq_(features[1].wild_status, '3')
    eq_(features[1].mutant_status, '0')
    eq_(features[1].pos_beg, 1)
    eq_(features[1].pos_end, 2)
    eq_(features[1].probability, 0.74)
    eq_(features[1].motif_class, 'm2')


@patch('hope.domain.features.providers.kmad.kmad.create')
def test_get_disorder_features(mock_kmad_create):
    sequence = 'SEQ'
    mock_kmad_create.return_value = {
        'prediction': {'consensus': [0, 1, 2, 0, 2]}
    }
    expected = [
        {'type_': 'DISORDER', 'source': 'kmad', 'position': 2, 'level': 1},
        {'type_': 'DISORDER', 'source': 'kmad', 'position': 3, 'level': 2},
        {'type_': 'DISORDER', 'source': 'kmad', 'position': 5, 'level': 2}
    ]

    features = KmadFeatureProvider._get_disorder_features(sequence)

    eq_(features[0].feature_type, 'DISORDER')
    eq_(features[0].source, 'kmad')
    eq_(features[0].position, 2)
    eq_(features[0].level, 1)
    eq_(features[1].feature_type, 'DISORDER')
    eq_(features[1].source, 'kmad')
    eq_(features[1].position, 3)
    eq_(features[1].level, 2)
    eq_(features[2].feature_type, 'DISORDER')
    eq_(features[2].source, 'kmad')
    eq_(features[2].position, 5)
    eq_(features[2].level, 2)
