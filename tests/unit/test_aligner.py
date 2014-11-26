from mock import patch
from nose.tools import eq_, with_setup

from hope.domain.models import Feature
from hope.domain.aligner import align_features, _create_alignment_lookup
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


@patch('hope.domain.aligner.mrs_clustal')
@with_setup(setup, teardown)
def test_align_features_key_error(mock_mrs_clustal):
    """
    Tests that a KeyError is not given when accessing the lookup table used
    during alignment.

    This test covers issue https://github.com/cmbi/hope-flask/issues/42.
    """
    alignment = {
        'user': '-----------------------DVSFRLSGADPRSYGMFIKDLRNALPFREKVYNIP' +
                'LLLPSVSGAGRYLLMHLFNYDGKTITVALDVTNVYIMGYLADTTSYFFNEPAAELASQ' +
                'YVFRDARRKITLPYSGNYERLQIAAGKPREKIPIGLPALDSAISTLLHYDSTAAAGAL' +
                'LVLIQTTAEAARFKYIEQQIQERAYRDEVPSLATISLENSWSGLSKQIQLAQGNNGIF' +
                'RTPIVLVDNKGNRVQITNVTSKVVTSNIQLLLNTRNI-----------------',
        'source': 'MSRFSVLSFLILAIFLGGSIVKGDVSFRLSGADPRSYGMFIKDLRNALPFREKVYN' +
                  'IPLLLPSVSGAGRYLLMHLFNYDGKTITVAVDVTNVYIMGYLADTTSYFFNEPAAE' +
                  'LASQYVFRDARRKITLPYSGNYERLQIAAGKPREKIPIGLPALDSAISTLLHYDST' +
                  'AAAGALLVLIQTTAEAARFKYIEQQIQERAYRDEVPSLATISLENSWSGLSKQIQL' +
                  'AQGNNGIFRTPIVLVDNKGNRVQITNVTSKVVTSNIQLLLNTRNIAEGDNGDVSTT' +
                  'HGFSSY'}

    mock_mrs_clustal.clustalw.return_value = alignment

    features = [Feature(type_='EXPOSED', class_='fixed', start=1, end=1,
                        source='reprof', note=None, properties={}),
                Feature(type_='EXPOSED', class_='fixed', start=2, end=2,
                        source='reprof', note=None, properties=None)]

    user_sequence = "DVSFRLSGADPRSYGMFIKDLRNALPFREKVYNIPLLLPSVSGAGRYLLMHLFNY" +\
                    "DGKTITVALDVTNVYIMGYLADTTSYFFNEPAAELASQYVFRDARRKITLPYSGN" +\
                    "YERLQIAAGKPREKIPIGLPALDSAISTLLHYDSTAAAGALLVLIQTTAEAARFK" +\
                    "YIEQQIQERAYRDEVPSLATISLENSWSGLSKQIQLAQGNNGIFRTPIVLVDNKG" +\
                    "NRVQITNVTSKVVTSNIQLLLNTRNI"
    source_sequence = "MSRFSVLSFLILAIFLGGSIVKGDVSFRLSGADPRSYGMFIKDLRNALPFREK" +\
                      "VYNIPLLLPSVSGAGRYLLMHLFNYDGKTITVAVDVTNVYIMGYLADTTSYFF" +\
                      "NEPAAELASQYVFRDARRKITLPYSGNYERLQIAAGKPREKIPIGLPALDSAI" +\
                      "STLLHYDSTAAAGALLVLIQTTAEAARFKYIEQQIQERAYRDEVPSLATISLE" +\
                      "NSWSGLSKQIQLAQGNNGIFRTPIVLVDNKGNRVQITNVTSKVVTSNIQLLLN" +\
                      "TRNIAEGDNGDVSTTHGFSSY"

    from hope.services.mrs import mrs_clustal
    from hope.default_settings import MRS_CLUSTAL_URL
    mrs_clustal.url = MRS_CLUSTAL_URL

    aligned_features = align_features(user_sequence, source_sequence, features)
    eq_(len(aligned_features), 0)


def test_create_alignment_lookup():
    usr_alignment = '-----AMELK-----'
    src_alignment = 'QQQQQAMELKRRRRR'
    lt = _create_alignment_lookup(usr_alignment, src_alignment)
    eq_(len(lt), 5)
    eq_(lt[6].user_sequence_pos, 1)
    eq_(lt[7].user_sequence_pos, 2)
    eq_(lt[8].user_sequence_pos, 3)
    eq_(lt[9].user_sequence_pos, 4)
    eq_(lt[10].user_sequence_pos, 5)
