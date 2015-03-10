from mock import patch
from nose.tools import eq_, with_setup

from hope.domain.aligner import (align_features, get_aligned_position,
                                 _create_alignment_lookup)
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

    features = [{'type_': 'FAKE', 'class_': '', 'beg': 15, 'end': 15,
                 'source': '', 'note': None},
                {'type_': 'FAKE', 'class_': '', 'beg': 10, 'end': 15,
                 'source': '', 'note': None}]

    user_sequence = 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'
    source_sequence = 'TTCPSIVARSNVCRLPPPPEAICATYTGCIIIPGATCPGDYANAAA'
    aligned_features = align_features(user_sequence, source_sequence, features)
    eq_(len(aligned_features), 3)
    eq_(aligned_features[0]['beg'], 18)
    eq_(aligned_features[0]['end'], 18)
    eq_(aligned_features[1]['beg'], 11)
    eq_(aligned_features[1]['end'], 11)
    eq_(aligned_features[2]['beg'], 14)
    eq_(aligned_features[2]['end'], 18)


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

    features = [{'type_': 'EXPOSED', 'class_': 'fixed', 'beg': 1, 'end': 1,
                 'source': 'reprof', 'note': None},
                {'type_': 'EXPOSED', 'class_': 'fixed', 'beg': 2, 'end': 2,
                 'source': 'reprof', 'note': None}]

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


def test_create_alignment_lookup_src_shorter():
    usr_alignment = 'QQQQQAMELKRRRRR'
    src_alignment = '-----AMELK-----'
    lt = _create_alignment_lookup(usr_alignment, src_alignment)
    eq_(len(lt), 5)
    eq_(lt[1].user_sequence_pos, 6)
    eq_(lt[2].user_sequence_pos, 7)
    eq_(lt[3].user_sequence_pos, 8)
    eq_(lt[4].user_sequence_pos, 9)
    eq_(lt[5].user_sequence_pos, 10)


@patch('hope.domain.aligner.mrs_clustal')
def test_get_aligned_pos(mock_mrs_clustal):
    alignment = {
        'sequence1': '----------------------------------------------------' +
                     '------------------------DCCIIRVSLDVDNGNMYKSILVTSQDKA' +
                     'PAVIRKAMDKHN--LE-EEEPEDYELLQILSDDRKLKIPENANVFYAMNSTA' +
                     'NYD----FVLKKRT-------------',
        'sequence2': 'IWQHPRFAAKKRSSMVKFHCYTNHSGALTWFRKRGSQQPQELVSGRIVQTQN' +
                     'GSVYTLTIQNIQYEDNGIYFCKQKDSCGTELLVLGFCSQIWQHPRFAAKKRS' +
                     'SMVKFHCYTNHSGALTWFRKRGSQQPQELVSEEGRIVQTQNGSVYTLTIQNI' +
                     'QYEDNGIYFCKQKCNVTDSCGTELLVL'
    }

    mock_mrs_clustal.clustalw.return_value = alignment

    sequence1 = "DCCIIRVSLDVDNGNMYKSILVTSQDKAPAVIRKAMDKHNLEEEEPEDYELLQILSDD" +\
                "RKLKIPENANVFYAMNSTANYDFVLKKRT"
    sequence2 = "IWQHPRFAAKKRSSMVKFHCYTNHSGALTWFRKRGSQQPQELVSGRIVQTQNGSVYT" +\
                "LTIQNIQYEDNGIYFCKQKDSCGTELLVLGFCSQIWQHPRFAAKKRSSMVKFHCYTN" +\
                "HSGALTWFRKRGSQQPQELVSEEGRIVQTQNGSVYTLTIQNIQYEDNGIYFCKQKCN" +\
                "VTDSCGTELLVL"
    position = 70
    aligned_position = get_aligned_position(sequence1, sequence2, position)
    eq_(aligned_position, 149)


@patch('hope.domain.aligner.mrs_clustal')
def test_get_aligned_pos_3M6O(mock_mrs_clustal):
    alignment = {
        'sequence1': 'MEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDMIGLSAPQVGLN' +
                     'VQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRP' +
                     'QSVKIDARDITGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIR' +
                     'EELEALEKKYEEKTGLPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNL' +
                     'VDAMFDVMYKTDMIGLSAPQVGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKY' +
                     'SDKLVPFDEGCLSFPGIYAEVVRPQSVKIDARDITGERFSISLSRLPARIFQ' +
                     'HEYDHLEGVLFFDRMTDQVLDSIREELEALEKKYEEKTGLPSPERVEAMEIV' +
                     'EYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDMIGLSAPQVGLNVQLM' +
                     'VFNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRPQSVK' +
                     'IDARDITGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIREELE' +
                     'ALEKKYEEKTGLPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNLVDAM' +
                     'FDVMYKTDMIGLSAPQVGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKL' +
                     'VPFDEGCLSFPGIYAEVVRPQSVKIDARDITGERFSISLSRLPARIFQHEYD' +
                     'HLEGVLFFDRMTDQVLDSIREELEALEKKYEEKTGLPSPERVEA',
        'sequence2': 'MEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDGIGLSAPQVGLN' +
                     'VQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRP' +
                     'QSVKIDARDITGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIR' +
                     'EELEALEKKYEEKTGLPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNL' +
                     'VDAMFDVMYKTDGIGLSAPQVGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKY' +
                     'SDKLVPFDEGCLSFPGIYAEVVRPQSVKIDARDITGERFSISLSRLPARIFQ' +
                     'HEYDHLEGVLFFDRMTDQVLDSIREELEALEKKYEEKTGLPSPERVEA----' +
                     '----------------------------------------------------' +
                     '----------------------------------------------------' +
                     '----------------------------------------------------' +
                     '----------------------------------------------------' +
                     '----------------------------------------------------' +
                     '----------------------------------------------------' +
                     '--------------------------------------------'
    }
    mock_mrs_clustal.clustalw.return_value = alignment

    sequence1 = "MEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDMIGLSAPQVGLNVQLMV" +\
                "FNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRPQSVKIDARDI" +\
                "TGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIREELEALEKKYEEKTG" +\
                "LPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDMIGLSAPQ" +\
                "VGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRPQ" +\
                "SVKIDARDITGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIREELEAL" +\
                "EKKYEEKTGLPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKT" +\
                "DMIGLSAPQVGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPG" +\
                "IYAEVVRPQSVKIDARDITGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLD" +\
                "SIREELEALEKKYEEKTGLPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNLVD" +\
                "AMFDVMYKTDMIGLSAPQVGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKLVPF" +\
                "DEGCLSFPGIYAEVVRPQSVKIDARDITGERFSISLSRLPARIFQHEYDHLEGVLFF" +\
                "DRMTDQVLDSIREELEALEKKYEEKTGLPSPERVEA"
    sequence2 = "MEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDGIGLSAPQVGLNVQLMV" +\
                "FNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRPQSVKIDARDI" +\
                "TGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIREELEALEKKYEEKTG" +\
                "LPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDGIGLSAPQ" +\
                "VGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRPQ" +\
                "SVKIDARDITGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIREELEAL" +\
                "EKKYEEKTGLPSPERVEA"
    position = 100
    aligned_position = get_aligned_position(sequence1, sequence2, position)
    eq_(aligned_position, 100)


def test_create_alignment_lookup_2Z0Z():
    usr_alignment = 'MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRFLSRAPVAPTEEALRAHLEGLLGEPGRVNWAILFGKEVAGRISVIAPEPEHAKLELGTMLFKPFWGSPANKEAKYLLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAVREGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEARLYGASGNP'
    src_alignment = 'MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRFLSRAPVAPTEEALRAHLEGLLGEPGRVNWAILFGKEVAGRISVIAPEPEHAKLELGTMLFKPFWGSPANKEAKYLLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAVREGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEARLYGASGNP'
    lt = _create_alignment_lookup(usr_alignment, src_alignment)
    eq_(len(lt), 194)
