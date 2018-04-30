from unittest.mock import patch

from nose.tools import eq_, with_setup

from hope.domain.aligner import (align_features, get_aligned_position,
                                 _create_alignment_lookup)
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.disable()


def teardown():
    cm.enable()


@patch('hope.domain.aligner.emboss_needle')
@with_setup(setup, teardown)
def test_align_features(mock_emboss_needle):
    alignment = {
        'sequencea': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN---',
        'sequenceb': 'TT-CPSIVARS--NVCRLPPPPEAICATYTGCIIIPGATCPGDYANAAA'
    }

    mock_emboss_needle.run.return_value = alignment

    features = [{'type_': 'FAKE', 'beg': 15, 'end': 15,
                 'source': '', 'note': None},
                {'type_': 'FAKE', 'beg': 10, 'end': 15,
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


@patch('hope.domain.aligner.emboss_needle')
@with_setup(setup, teardown)
def test_align_features_3imo_torsion_angles(mock_emboss_needle):
    alignment = {
        'sequencea': 'NVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVVKAVYDKNSGT' +
                     'SANPGVGGFSFSAVPDGLNKNAITFAWEVFYPKGFDFARGGKHGGTFIG' +
                     'HGAASGYQHSKTGASNRIMWQEKGGVIDYIYPPSDLKQKIPGLDPEGHG' +
                     'IGFFQDDFKNALKYDVWNRIEIGTKMNTFKNGIPQLDGESYVIVNGKKE' +
                     'VLKRINWSRSPDLLISRFDWNTFFGGPLPSPKNQVAYFTNFQMKKYE--' +
                     '-------------------------------------------------' +
                     '-------------------------------------------------' +
                     '-------------------------------------------------' +
                     '-------------------------------------------------' +
                     '--------------------------------------------',
        'sequenceb': 'NVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVVKAVYDKNS' +
                     'GTSANPGVGGFSFSAVPDGLNKNAITFAWEVFYPKGFDFARGGKHGG' +
                     'TFIGHGAASGYQHSKTGASNRIMWQEKGGVIDYIYPPSDLKQKIPGL' +
                     'DPEGHGIGFFQDDFKNALKYDVWNRIEIGTKMNTFKNGIPQLDGESY' +
                     'VIVNGKKEVLKRINWSRSPDLLISRFDWNTFFGGPLPSPKNQVAYFT' +
                     'NFQMKKYENVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVV' +
                     'KAVYDKNSGTSANPGVGGFSFSAVPDGLNKNAITFAWEVFYPKGFDF' +
                     'ARGGKHGGTFIGHGAASGYQHSKTGASNRIMWQEKGGVIDYIYPPSD' +
                     'LKQKIPGLDPEGHGIGFFQDDFKNALKYDVWNRIEIGTKMNTFKNGI' +
                     'PQLDGESYVIVNGKKEVLKRINWSRSPDLLISRFDWNTFFGGPLPSP' +
                     'KNQVAYFTNFQMKKY'
    }

    mock_emboss_needle.run.return_value = alignment

    features = [
        {'position': 94, 'score': 170.828,
         'source': 'whatif', 'type_': 'PHI'},
        {'position': 94, 'score': -153.8448,
         'source': 'whatif', 'type_': 'PSI'},
        {'position': 95, 'score': -113.4379,
         'source': 'whatif', 'type_': 'PHI'},
        {'position': 95, 'score': 142.5199,
         'source': 'whatif', 'type_': 'PSI'}]

    user_sequence = 'NVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVVKAVYDKNSGTSANPG' +\
                    'VGGFSFSAVPDGLNKNAITFAWEVFYPKGFDFARGGKHGGTFIGHGAASGYQHS' +\
                    'KTGASNRIMWQEKGGVIDYIYPPSDLKQKIPGLDPEGHGIGFFQDDFKNALKYD' +\
                    'VWNRIEIGTKMNTFKNGIPQLDGESYVIVNGKKEVLKRINWSRSPDLLISRFDW' +\
                    'NTFFGGPLPSPKNQVAYFTNFQMKKYE'
    source_sequence = 'TNVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVVKAVYDKNSGTSA' +\
                      'NPGVGGFSFSAVPDGLNKNAITFAWEVFYPKGFDFARGGKHGGTFIGHGAAS' +\
                      'GYQHSKTGASNRIMWQEKGGVIDYIYPPSDLKQKIPGLDPEGHGIGFFQDDF' +\
                      'KNALKYDVWNRIEIGTKMNTFKNGIPQLDGESYVIVNGKKEVLKRINWSRSP' +\
                      'DLLISRFDWNTFFGGPLPSPKNQVAYFTNFQMKKYELEHHHHHHTNVISTLD' +\
                      'LNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVVKAVYDKNSGTSANPGVGGFS' +\
                      'FSAVPDGLNKNAITFAWEVFYPKGFDFARGGKHGGTFIGHGAASGYQHSKTG' +\
                      'ASNRIMWQEKGGVIDYIYPPSDLKQKIPGLDPEGHGIGFFQDDFKNALKYDV' +\
                      'WNRIEIGTKMNTFKNGIPQLDGESYVIVNGKKEVLKRINWSRSPDLLISRFD' +\
                      'WNTFFGGPLPSPKNQVAYFTNFQMKKYELEHHHHHH'
    a_features = align_features(user_sequence, source_sequence, features)
    eq_(len(a_features), 4)
    eq_(a_features[0]['position'], 94)
    eq_(a_features[0]['type_'], 'PHI')
    eq_(a_features[0]['score'], 170.828)
    eq_(a_features[1]['position'], 94)
    eq_(a_features[1]['type_'], 'PSI')
    eq_(a_features[1]['score'], -153.8448)
    eq_(a_features[2]['position'], 95)
    eq_(a_features[2]['type_'], 'PHI')
    eq_(a_features[2]['score'], -113.4379)
    eq_(a_features[3]['position'], 95)
    eq_(a_features[3]['type_'], 'PSI')
    eq_(a_features[3]['score'], 142.5199)


@patch('hope.domain.aligner.emboss_needle')
@with_setup(setup, teardown)
def test_align_features_key_error(mock_emboss_needle):
    """
    Tests that a KeyError is not given when accessing the lookup table used
    during alignment.

    This test covers issue https://github.com/cmbi/hope-flask/issues/42.
    """
    alignment = {
        'sequencea': '-----------------------DVSFRLSGADPRSYGMFIKDLRNALPFREKVYNIP' +
                     'LLLPSVSGAGRYLLMHLFNYDGKTITVALDVTNVYIMGYLADTTSYFFNEPAAELASQ' +
                     'YVFRDARRKITLPYSGNYERLQIAAGKPREKIPIGLPALDSAISTLLHYDSTAAAGAL' +
                     'LVLIQTTAEAARFKYIEQQIQERAYRDEVPSLATISLENSWSGLSKQIQLAQGNNGIF' +
                     'RTPIVLVDNKGNRVQITNVTSKVVTSNIQLLLNTRNI-----------------',
        'sequenceb': 'MSRFSVLSFLILAIFLGGSIVKGDVSFRLSGADPRSYGMFIKDLRNALPFREKVYN' +
                     'IPLLLPSVSGAGRYLLMHLFNYDGKTITVAVDVTNVYIMGYLADTTSYFFNEPAAE' +
                     'LASQYVFRDARRKITLPYSGNYERLQIAAGKPREKIPIGLPALDSAISTLLHYDST' +
                     'AAAGALLVLIQTTAEAARFKYIEQQIQERAYRDEVPSLATISLENSWSGLSKQIQL' +
                     'AQGNNGIFRTPIVLVDNKGNRVQITNVTSKVVTSNIQLLLNTRNIAEGDNGDVSTT' +
                     'HGFSSY'
    }

    mock_emboss_needle.run.return_value = alignment

    features = [{'type_': 'EXPOSED', 'beg': 1, 'end': 1,
                 'source': 'reprof', 'note': None},
                {'type_': 'EXPOSED', 'beg': 2, 'end': 2,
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




@patch('hope.domain.aligner.emboss_needle')
def test_get_aligned_pos(mock_emboss_needle):
    alignment = {
        'sequencea': '----------------------------------------------------' +
                     '------------------------DCCIIRVSLDVDNGNMYKSILVTSQDKA' +
                     'PAVIRKAMDKHN--LE-EEEPEDYELLQILSDDRKLKIPENANVFYAMNSTA' +
                     'NYD----FVLKKRT-------------',
        'sequenceb': 'IWQHPRFAAKKRSSMVKFHCYTNHSGALTWFRKRGSQQPQELVSGRIVQTQN' +
                     'GSVYTLTIQNIQYEDNGIYFCKQKDSCGTELLVLGFCSQIWQHPRFAAKKRS' +
                     'SMVKFHCYTNHSGALTWFRKRGSQQPQELVSEEGRIVQTQNGSVYTLTIQNI' +
                     'QYEDNGIYFCKQKCNVTDSCGTELLVL'
    }

    mock_emboss_needle.run.return_value = alignment

    sequence1 = "DCCIIRVSLDVDNGNMYKSILVTSQDKAPAVIRKAMDKHNLEEEEPEDYELLQILSDD" +\
                "RKLKIPENANVFYAMNSTANYDFVLKKRT"
    sequence2 = "IWQHPRFAAKKRSSMVKFHCYTNHSGALTWFRKRGSQQPQELVSGRIVQTQNGSVYT" +\
                "LTIQNIQYEDNGIYFCKQKDSCGTELLVLGFCSQIWQHPRFAAKKRSSMVKFHCYTN" +\
                "HSGALTWFRKRGSQQPQELVSEEGRIVQTQNGSVYTLTIQNIQYEDNGIYFCKQKCN" +\
                "VTDSCGTELLVL"
    position = 70
    chain_id, aligned_position = get_aligned_position(sequence1,
                                                      {'A': sequence2},
                                                      position)
    eq_(aligned_position, 149)


@patch('hope.domain.aligner.emboss_needle')
def test_get_aligned_pos_lowercase(mock_emboss_needle):
    alignment = {
        'sequencea': '----------------------------------------------------' +
                     '------------------------dcciirvsldvdngnmyksilvtsqdka' +
                     'pavirkamdkhn--le-eeepedyellqilsddrklkipenanvfyamnsta' +
                     'nyd----fvlkkrt-------------',
        'sequenceb': 'IWQHPRFAAKKRSSMVKFHCYTNHSGALTWFRKRGSQQPQELVSGRIVQTQN' +
                     'GSVYTLTIQNIQYEDNGIYFCKQKDSCGTELLVLGFCSQIWQHPRFAAKKRS' +
                     'SMVKFHCYTNHSGALTWFRKRGSQQPQELVSEEGRIVQTQNGSVYTLTIQNI' +
                     'QYEDNGIYFCKQKCNVTDSCGTELLVL'
    }

    mock_emboss_needle.run.return_value = alignment

    sequence1 = "dcciirvsldvdngnmyksilvtsqdkapavirkamdkhnleeeepedyellqilsd" +\
                "drklkipenanvfyamnstanydfvlkkrt"
    sequence2 = "IWQHPRFAAKKRSSMVKFHCYTNHSGALTWFRKRGSQQPQELVSGRIVQTQNGSVYT" +\
                "LTIQNIQYEDNGIYFCKQKDSCGTELLVLGFCSQIWQHPRFAAKKRSSMVKFHCYTN" +\
                "HSGALTWFRKRGSQQPQELVSEEGRIVQTQNGSVYTLTIQNIQYEDNGIYFCKQKCN" +\
                "VTDSCGTELLVL"
    position = 70
    chain_id, aligned_position = get_aligned_position(sequence1,
                                                      {'A': sequence2},
                                                      position)
    eq_(aligned_position, 149)


@patch('hope.domain.aligner.emboss_needle')
def test_get_aligned_pos_3M6O(mock_emboss_needle):
    alignment = {
        'sequencea': 'MEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDMIGLSAPQVGLN' +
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
        'sequenceb': 'MEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDGIGLSAPQVGLN' +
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
    mock_emboss_needle.run.return_value = alignment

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
    chain_id, aligned_position = get_aligned_position(sequence1,
                                                      {'A': sequence2},
                                                      position)
    eq_(aligned_position, 100)


def test_create_alignment_lookup_2Z0Z():
    usr_alignment = 'MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRFLSRAPVAPTEEALRAHLEGLLGEPGRVNWAILFGKEVAGRISVIAPEPEHAKLELGTMLFKPFWGSPANKEAKYLLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAVREGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEARLYGASGNP'
    src_alignment = 'MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRFLSRAPVAPTEEALRAHLEGLLGEPGRVNWAILFGKEVAGRISVIAPEPEHAKLELGTMLFKPFWGSPANKEAKYLLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAVREGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEARLYGASGNP'
    lt = _create_alignment_lookup(usr_alignment, src_alignment)
    eq_(len(lt), 194)


@patch('hope.domain.aligner.emboss_needle')
def test_align_features_p00439_s310y(mock_emboss_needle):
    alignment = {
        'sequencea': 'MSTAVLENPGLGRKLSDFGQETSYIEDNCNQNGAISLIFSLKEEVGALAK' +
                     'VLRLFEENDVNLTHIESRPSRLKKDEYEFFTHLDKRSLPALTNIIKILRH' +
                     'DIGATVHELSRDKKKDTVPWFPRTIQELDRFANQILSYGAELDADHPGFK' +
                     'DPVYRARRKQFADIAYNYRHGQPIPRVEYMEEEKKTWGTVFKTLKSLYKT' +
                     'HACYEYNHIFPLLEKYCGFHEDNIPQLEDVSQFLQTCTGFRLRPVAGLLS' +
                     'SRDFLGGLAFRVFHCTQYIRHGSKPMYTPEPDICHELLGHVPLFSDRSFA' +
                     'QFSQEIGLASLGAPDEYIEKLATIYWFTVEFGLCKQGDSIKAYGAGLLSS' +
                     'FGELQYCLSEKPKLLPLELEKTAIQNYTVTEFQPLYYVAESFNDAKEKVR' +
                     'NFAATIPRPFSVRYDPYTQRIEVLDNTQQLKILADSINSEIGILCSALQK' +
                     'IK',
        'sequenceb': '------------------------------------------------' +
                     '------------------------------------------------' +
                     '---------------------VPWFPRTIQELDRFANQILSYGAELDA' +
                     'DHPGFKDPVYRARRKQFADIAYNYRHGQPIPRVEYMEEEKKTWGTVFK' +
                     'TLKSLYKTHACYEYNHIFPLLEKYCGFHEDNIPQLEDVSQFLQTCTGF' +
                     'RLRPVAGLLSSRDFLGGLAFRVFHCTQYIRHGSKPMYTPEPDICHELL' +
                     'GHVPLFSDRSFAQFSQEIGLASLGAPDEYIEKLATIYWFTVEFGLCKQ' +
                     'GDSIKAYGAGLLSSFGELQYCLSEKPKLLPLELEKTAIQNYTVTEFQP' +
                     'LYYVAESFNDAKEKVRNFAATIPRPFSVRYDPYTQRIEVL--------' +
                     '--------------------'}
    mock_emboss_needle.run.return_value = alignment

    features = [
        {'beg': 1, 'end': 7, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 8, 'end': 16, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 17, 'end': 22, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 23, 'end': 25, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 26, 'end': 34, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 35, 'end': 50, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 51, 'end': 63, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 64, 'end': 84, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 85, 'end': 86, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 87, 'end': 100, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 101, 'end': 109, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 110, 'end': 121, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 122, 'end': 123, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 124, 'end': 127, 'source': 'whatif', 'type_': 'STRAND'},
        {'beg': 128, 'end': 133, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 134, 'end': 141, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 142, 'end': 144, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 145, 'end': 148, 'source': 'whatif', 'type_': 'STRAND'},
        {'beg': 149, 'end': 165, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 166, 'end': 172, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 173, 'end': 173, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 174, 'end': 177, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 178, 'end': 179, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 180, 'end': 193, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 194, 'end': 197, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 198, 'end': 210, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 211, 'end': 215, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 216, 'end': 219, 'source': 'whatif', 'type_': 'STRAND'},
        {'beg': 220, 'end': 221, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 222, 'end': 225, 'source': 'whatif', 'type_': 'STRAND'},
        {'beg': 226, 'end': 227, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 228, 'end': 231, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 232, 'end': 233, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 234, 'end': 240, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 241, 'end': 245, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 246, 'end': 249, 'source': 'whatif', 'type_': 'STRAND'},
        {'beg': 250, 'end': 251, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 252, 'end': 255, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 256, 'end': 267, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 268, 'end': 272, 'source': 'whatif', 'type_': 'STRAND'},
        {'beg': 273, 'end': 274, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 275, 'end': 287, 'source': 'whatif', 'type_': 'HELIX'},
        {'beg': 288, 'end': 294, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 295, 'end': 298, 'source': 'whatif', 'type_': 'STRAND'},
        {'beg': 299, 'end': 302, 'source': 'whatif', 'type_': 'TURN'},
        {'beg': 303, 'end': 306, 'source': 'whatif', 'type_': 'STRAND'},
        {'beg': 307, 'end': 307, 'source': 'whatif', 'type_': 'TURN'}]

    user_sequence = 'MSTAVLENPGLGRKLSDFGQETSYIEDNCNQNGAISLIFSLKEEVGALAKVLRLF' +\
                    'EENDVNLTHIESRPSRLKKDEYEFFTHLDKRSLPALTNIIKILRHDIGATVHELS' +\
                    'RDKKKDTVPWFPRTIQELDRFANQILSYGAELDADHPGFKDPVYRARRKQFADIA' +\
                    'YNYRHGQPIPRVEYMEEEKKTWGTVFKTLKSLYKTHACYEYNHIFPLLEKYCGFH' +\
                    'EDNIPQLEDVSQFLQTCTGFRLRPVAGLLSSRDFLGGLAFRVFHCTQYIRHGSKP' +\
                    'MYTPEPDICHELLGHVPLFSDRSFAQFSQEIGLASLGAPDEYIEKLATIYWFTVE' +\
                    'FGLCKQGDSIKAYGAGLLSSFGELQYCLSEKPKLLPLELEKTAIQNYTVTEFQPL' +\
                    'YYVAESFNDAKEKVRNFAATIPRPFSVRYDPYTQRIEVLDNTQQLKILADSINSE' +\
                    'IGILCSALQKIK'
    source_sequence = 'VPWFPRTIQELDRFANQILSYGAELDADHPGFKDPVYRARRKQFADIAYNYRH' +\
                      'GQPIPRVEYMEEEKKTWGTVFKTLKSLYKTHACYEYNHIFPLLEKYCGFHEDN' +\
                      'IPQLEDVSQFLQTCTGFRLRPVAGLLSSRDFLGGLAFRVFHCTQYIRHGSKPM' +\
                      'YTPEPDICHELLGHVPLFSDRSFAQFSQEIGLASLGAPDEYIEKLATIYWFTV' +\
                      'EFGLCKQGDSIKAYGAGLLSSFGELQYCLSEKPKLLPLELEKTAIQNYTVTEF' +\
                      'QPLYYVAESFNDAKEKVRNFAATIPRPFSVRYDPYTQRIEVL'

    aligned_features = align_features(user_sequence, source_sequence, features)

    eq_(len(aligned_features), 47)
    eq_(aligned_features[0]['beg'], 118)
    eq_(aligned_features[0]['end'], 124)
    eq_(aligned_features[0]['source_beg'], 1)
    eq_(aligned_features[0]['source_end'], 7)
    eq_(aligned_features[23]['beg'], 297)
    eq_(aligned_features[23]['end'], 310)
    eq_(aligned_features[23]['source_beg'], 180)
    eq_(aligned_features[23]['source_end'], 193)


@patch('hope.domain.aligner.emboss_needle')
def test_align_features_p68091_i290t(mock_emboss_needle):
    alignment = {
        'sequencea': 'MPNIKIFSGSSHQDLSQKIADRLGLELGKVVTKKFSNQETCVEIGESVRGEDVYIVQSGC' +
                     'GEINDNLMELLIMINACKIASASRVTAVIPCFPYARQDKKDKSRAPISAKLVANMLSVAG' +
                     'ADHIITMDLHASQIQGFFDIPVDNLYAEPAVLKWIRENISEWRNCTIVSPDAGGAKRVTS' +
                     'IADRLNVDFALIHKERKKANEVDRMVLVGDVKDRVAILVDDMADTCGTICHAADKLLSAG' +
                     'ATRVYAILTHGIFSGPAISRINNACFEAVVVTNTIPQEDKMKHCSKIQVIDISMILAEAI' +
                     'RRTHNGESVSYLFSHVPL',
        'sequenceb': '--NIKIFSGSSHQDLSQKIADRLGLELGKVVTKKFSNQETCVEIGESVRGEDVYIVQS' +
                     'GCGEINDNLMELLIMINACKIASASRVTAVIPCFPYARQDKKDKSRAPISAKLVANML' +
                     'SVAGADHIITMDLHASQIQGFFDIPVDNLYAEPAVLKWIRENISEWRNCTIVSPDAGG' +
                     'AKRVTSIADRLNVDFALIHKE-------DRMVLVGDVKDRVAILVDDMADTCGTICHA' +
                     'ADKLLSAGATRVYAILTHGIFSGPAISRINNACFEAVVVTNTIPQEDKMKHCSKIQVI' +
                     'DISMILAEAIRRTHNGESVSYLF-----'
    }
    mock_emboss_needle.run.return_value = alignment

    features = [
        {'mutant': 'V', 'note': '0.984649122807', 'position': 290,
         'score': 1.0, 'source': 'hssp', 'type_': 'PROFILE_HSSP'},
        {'mutant': 'L', 'note': '0.984649122807', 'position': 290,
         'score': 1.0, 'source': 'hssp', 'type_': 'PROFILE_HSSP'},
        {'mutant': 'I', 'note': '0.984649122807', 'position': 290,
         'score': 96.0, 'source': 'hssp', 'type_': 'PROFILE_HSSP'},
        {'mutant': 'M', 'note': '0.984649122807', 'position': 290,
         'score': 2.0, 'source': 'hssp', 'type_': 'PROFILE_HSSP'},
        {'mutant': 'A', 'note': '0.984649122807', 'position': 290,
         'score': 1.0, 'source': 'hssp', 'type_': 'PROFILE_HSSP'}
    ]

    usr_sequence = 'MPNIKIFSGSSHQDLSQKIADRLGLELGKVVTKKFSNQETCVEIGESVRGEDVYI' +\
                   'VQSGCGEINDNLMELLIMINACKIASASRVTAVIPCFPYARQDKKDKSRAPISAK' +\
                   'LVANMLSVAGADHIITMDLHASQIQGFFDIPVDNLYAEPAVLKWIRENISEWRNC' +\
                   'TIVSPDAGGAKRVTSIADRLNVDFALIHKERKKANEVDRMVLVGDVKDRVAILVD' +\
                   'DMADTCGTICHAADKLLSAGATRVYAILTHGIFSGPAISRINNACFEAVVVTNTI' +\
                   'PQEDKMKHCSKIQVIDISMILAEAIRRTHNGESVSYLFSHVPL'
    src_sequence = 'NIKIFSGSSHQDLSQKIADRLGLELGKVVTKKFSNQETCVEIGESVRGEDVYIVQ' +\
                   'SGCGEINDNLMELLIMINACKIASASRVTAVIPCFPYARQDKKDKSRAPISAKLV' +\
                   'ANMLSVAGADHIITMDLHASQIQGFFDIPVDNLYAEPAVLKWIRENISEWRNCTI' +\
                   'VSPDAGGAKRVTSIADRLNVDFALIHKEDRMVLVGDVKDRVAILVDDMADTCGTI' +\
                   'CHAADKLLSAGATRVYAILTHGIFSGPAISRINNACFEAVVVTNTIPQEDKMKHC' +\
                   'SKIQVIDISMILAEAIRRTHNGESVSYLFSHVPNIKIFSGSSHQDLSQKIADRLG' +\
                   'LELGKVVTKKFSNQETCVEIGESVRGEDVYIVQSGCGEINDNLMELLIMINACKI' +\
                   'ASASRVTAVIPCFPYARQDKKDKSRAPISAKLVANMLSVAGADHIITMDLHASQI' +\
                   'QGFFDIPVDNLYAEPAVLKWIRENISEWRNCTIVSPDAGGAKRVTSIADRLNVDF' +\
                   'ALIHKEDRMVLVGDVKDRVAILVDDMADTCGTICHAADKLLSAGATRVYAILTHG' +\
                   'IFSGPAISRINNACFEAVVVTNTIPQEDKMKHCSKIQVIDISMILAEAIRRTHNG' +\
                   'ESVSYLF'

    aligned_features = align_features(usr_sequence, src_sequence, features)

    eq_(len(aligned_features), 5)
