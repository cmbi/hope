from mock import patch
from nose.tools import eq_, with_setup

from hope.domain.models import Feature
from hope.domain.aligner import align_features
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.domain.aligner.mrs_clustal')
@with_setup(setup, teardown)
def test_align_features(mock_mrs_clustal):
    alignment = {'user': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN---',
                 'source': 'TT-CPSIVARS--NVCRLPPPPEAICATYTGCIIIPGATCPGDYANAAA'}

    mock_mrs_clustal.clustalw.return_value = alignment

    features = [Feature(type_='FAKE', class_='', start=15, end=15, source='',
                        note='', properties=None),
                Feature(type_='FAKE', class_='', start=10, end=15, source='',
                        note='', properties=None)]

    user_sequence = 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
    source_sequence = 'TTCPSIVARSNVCRLPPPPEAICATYTGCIIIPGATCPGDYANAAA'
    aligned_features = align_features(user_sequence, source_sequence, features)
    eq_(len(aligned_features), 3)
    eq_(aligned_features[0].start, 18)
    eq_(aligned_features[0].end, 18)
    eq_(aligned_features[1].start, 11)
    eq_(aligned_features[1].end, 11)
    eq_(aligned_features[2].start, 14)
    eq_(aligned_features[2].end, 18)
