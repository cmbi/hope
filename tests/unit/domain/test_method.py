from unittest.mock import patch

from nose.tools import eq_, ok_, raises

from hope.domain.method import (_is_position_inside_alignment,
                                _has_required_modeling_percentage,
                                _set_hit_type,
                                _pick_best_pdb_hit,
                                _not_in_blacklist,
                                select_best_af_pdb,
                                select_best_of2_pdb)
from hope.services.types import ServiceError


def test_is_position_inside_alignment():
    # Only fields required in test are included in the hits below.
    hit = {
        'id': '1CRN',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'queryEnd': 46,
            'subjectStart': 1,
            'subjectEnd': 46,
            'queryAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'subjectAlignment': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
        }],
    }

    eq_(_is_position_inside_alignment(0, hit), False)
    eq_(_is_position_inside_alignment(1, hit), True)
    eq_(_is_position_inside_alignment(15, hit), True)
    eq_(_is_position_inside_alignment(46, hit), True)
    eq_(_is_position_inside_alignment(47, hit), False)


    hit = {
        'id': '1UX6',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 985,
            'queryAlignment': "ELVQTVNCDPGLAVGYDEFNAVDFSGTFFINTERDDDYAGFVFGYQSSSRFYVVMWKQVT" +
                              "QSYWDTNPTRAQGYSGLSVKVVNSTTGPGEHLRNALWHTGNTPGQVRTLWHDPRHIGWKD" +
                              "FTAYRWRLSHRPKTGFIRVVMYEGKKIMADSGPIYDKTYAGGRLGLFVFSQEMVFFSDLK" +
                              "YECRDP",
            'queryEnd': 1165,
            'subjectStart': 1,
            'subjectAlignment': "ELVQTVNSDPGLAVGYDEFNAVDFSGTFFINTERDDDYAGFVFGYQSSSRFYVVMWKQVT" +
                                "QSYWDTNPTRAQGYSGLSVKVVKSTTGPGEHLRNALWHTGNTPGQVRTLWHDPRHIGWKD" +
                                "FTAYRWRLSHRPKTGFIRVVMYEGKKIMADSGPIYDKTYAGGRLGLFVFSQEMVFFSDLK" +
                                "YECRDP",
            'subjectEnd': 181
        }]
    }

    eq_(_is_position_inside_alignment(816, hit), False)

def test_has_required_modeling_percentage():
    # Only fields required in test are included in the hits below.
    hit = {
        'id': '1CRN',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 105.0,
            'queryAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 46,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'}
        ],
    }
    eq_(_has_required_modeling_percentage(hit), True)


def test_set_hit_type():
    # Only fields required in test are included in the hits below.
    hit = {
        'id': '1CRN',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 105.0,
            'queryAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 46,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'}
        ],
    }
    _set_hit_type(hit)
    ok_('hit_type' in hit)
    eq_(hit['hit_type'], 'STRUCTURE')


@patch('hope.domain.method.mrs_search.call')
def test_pick_best_pdb_hit_s_t_low_id(mock_mrs_search):
    """
    Tests that when the first hit is a STRUCTURE and the second is a TEMPLATE,
    that when the percentage identity of the second hit is below 90, the first
    hit is chosen.
    """

    # Only Exp-Method and Resolution are returned as no other values are used by
    # the function under test.
    def get_search_result(method, databank, id_, *args, **kwargs):
        r_map = {
            ('GetEntry', 'pdbfinder2', '1CRN'): """Exp-Method   : X
                                                    Resolution  : 1.50""",
            ('GetEntry', 'pdbfinder2', '3SZS'): """Exp-Method   : X
                                                    Resolution  : 1.95""",
        }
        return r_map.get((method, databank, id_))
    mock_mrs_search.side_effect = get_search_result

    # Only fields required in test are included in the hits below.
    hits = [{
        'id': '1CRN',
        'hit_type': 'STRUCTURE',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 105.0,
            'queryAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 46,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'}
        ],
    }, {
        'id': '3SZS',
        'hit_type': 'TEMPLATE',
        'sequenceId': 'G',
        'hsps': [{
            'queryStart': 2,
            'bitScore': 38.0,
            'queryAlignment': 'TCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDY',
            'identity': 14,
            'midline': '+CC + +AR+ +N CR  G  +  C     CI +   TCP  +'
        }],
    }]

    hit = _pick_best_pdb_hit(hits[0], hits[1])
    eq_(hit, hits[0])


@patch('hope.domain.method.mrs_search.call')
def test_pick_best_pdb_hit_s_t_equal_all_properties(mock_mrs_search):
    """
    Tests that when the hits are equal on all properties, the hit that is first
    alphabetically is chosen.
    """

    # Only Exp-Method and Resolution are returned as no other values are used by
    # the function under test.
    def get_search_result(method, databank, id_, *args, **kwargs):
        r_map = {
            ('GetEntry', 'pdbfinder2', '1CCM'): "Exp-Method   : NMR",
            ('GetEntry', 'pdbfinder2', '1CCN'): "Exp-Method   : NMR"
        }
        return r_map.get((method, databank, id_))
    mock_mrs_search.side_effect = get_search_result

    # Only fields required in test are included in the hits below.
    hits = [{
        'id': '1CCM',
        'hit_type': 'TEMPLATE',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 104.0,
            'queryAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 45,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEA+CATYTGCIIIPGATCPGDYAN'}
        ],
    }, {
        'id': '1CCN',
        'hit_type': 'TEMPLATE',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 104.0,
            'queryAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 45,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEA+CATYTGCIIIPGATCPGDYAN'
        }],
    }]

    hit = _pick_best_pdb_hit(hits[0], hits[1])
    eq_(hit, hits[0])


@patch('hope.domain.method.mrs_search.call')
@raises(ServiceError)
def test_pick_best_pdb_hit_mrs_error(mock_mrs_search):
    mock_mrs_search.side_effect = ServiceError('error in mrs')

    # Only fields required in test are included in the hits below.
    hits = [{
        'id': '1CRN',
        'hit_type': 'STRUCTURE',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 105.0,
            'queryAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 46,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'}
        ],
    }, {
        'id': '3SZS',
        'hit_type': 'TEMPLATE',
        'sequenceId': 'G',
        'hsps': [{
            'queryStart': 2,
            'bitScore': 38.0,
            'queryAlignment': 'TCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDY',
            'identity': 14,
            'midline': '+CC + +AR+ +N CR  G  +  C     CI +   TCP  +'
        }],
    }]

    hit = _pick_best_pdb_hit(hits[0], hits[1])
    eq_(hit, hits[0])


@patch('hope.domain.method.mrs_search.call')
def test_pick_best_pdb_hit_mrs_both_in_pdbfinder2(mock_mrs_search):
    mock_mrs_search.side_effect = [
        " Date        : 2008-12-23\nExp-Method   : X\n Resolution  : 2.90",
        " Date        : 2012-06-06\nExp-Method   : X\n Resolution  : 2.75"
    ]

    # Only fields required in test are included in the hits below.
    hits = [{
        'id': '3EQM',
        'hit_type': 'STRUCTURE',
        #'sequenceId': '',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 1015.0,
            'queryAlignment': 'MVLEMLNPIHYNITSIVPEAMPAATMPVLLLTGLFLLVWNYEGTSSIPGPGYCMGIGPLISHGRFLWMGIGSACNYYNRVYGEFMRVWISGEETLIISKSSSMFHIMKHNHYSSRFGSKLGLQCIGMHEKGIIFNNNPELWKTTRPFFMKALSGPGLVRMVTVCAESLKTHLDRLEEVTNESGYVDVLTLLRRVMLDTSNTLFLRIPLDESAIVVKIQGYFDAWQALLIKPDIFFKISWLYKKYEKSVKDLKDAIEVLIAEKRRRISTEEKLEECMDFATELILAEKRGDLTRENVNQCILEMLIAAPDTMSVSLFFMLFLIAKHPNVEEAIIKEIQTVIGERDIKIDDIQKLKVMENFIYESMRYQPVVDLVMRKALEDDVIDGYPVKKGTNIILNIGRMHRLEFFPKPNEFTLENFAKNVPYRYFQPFGFGPRGCAGKYIAMVMMKAILVTLLRRFHVKTLQGQCVESIQKIHDLSLHPDETKNMLEMIFTPRNSDRCLEH',
            'identity': 503,
            'midline': 'MVLEMLNPIHYNITSIVPEAMPAATMPVLLLTGLFLLVWNYEGTSSIPGPGYCMGIGPLISHGRFLWMGIGSACNYYNRVYGEFMRVWISGEETLIISKSSSMFHIMKHNHYSSRFGSKLGLQCIGMHEKGIIFNNNPELWKTTRPFFMKALSGPGLVRMVTVCAESLKTHLDRLEEVTNESGYVDVLTLLRRVMLDTSNTLFLRIPLDESAIVVKIQGYFDAWQALLIKPDIFFKISWLYKKYEKSVKDLKDAIEVLIAEKRRRISTEEKLEECMDFATELILAEKRGDLTRENVNQCILEMLIAAPDTMSVSLFFMLFLIAKHPNVEEAIIKEIQTVIGERDIKIDDIQKLKVMENFIYESMRYQPVVDLVMRKALEDDVIDGYPVKKGTNIILNIGRMHRLEFFPKPNEFTLENFAKNVPYRYFQPFGFGPRGCAGKYIAMVMMKAILVTLLRRFHVKTLQGQCVESIQKIHDLSLHPDETKNMLEMIFTPRNSDRCLEH'}
        ],
    }, {
        'id': '3S79',
        'hit_type': 'STRUCTURE',
        #'sequenceId': '',
        'hsps': [{
            'queryStart': 1,
            'bitScore': 1015.0,
            'queryAlignment': 'MVLEMLNPIHYNITSIVPEAMPAATMPVLLLTGLFLLVWNYEGTSSIPGPGYCMGIGPLISHGRFLWMGIGSACNYYNRVYGEFMRVWISGEETLIISKSSSMFHIMKHNHYSSRFGSKLGLQCIGMHEKGIIFNNNPELWKTTRPFFMKALSGPGLVRMVTVCAESLKTHLDRLEEVTNESGYVDVLTLLRRVMLDTSNTLFLRIPLDESAIVVKIQGYFDAWQALLIKPDIFFKISWLYKKYEKSVKDLKDAIEVLIAEKRRRISTEEKLEECMDFATELILAEKRGDLTRENVNQCILEMLIAAPDTMSVSLFFMLFLIAKHPNVEEAIIKEIQTVIGERDIKIDDIQKLKVMENFIYESMRYQPVVDLVMRKALEDDVIDGYPVKKGTNIILNIGRMHRLEFFPKPNEFTLENFAKNVPYRYFQPFGFGPRGCAGKYIAMVMMKAILVTLLRRFHVKTLQGQCVESIQKIHDLSLHPDETKNMLEMIFTPRNSDRCLEH',
            'identity': 503,
            'midline': 'MVLEMLNPIHYNITSIVPEAMPAATMPVLLLTGLFLLVWNYEGTSSIPGPGYCMGIGPLISHGRFLWMGIGSACNYYNRVYGEFMRVWISGEETLIISKSSSMFHIMKHNHYSSRFGSKLGLQCIGMHEKGIIFNNNPELWKTTRPFFMKALSGPGLVRMVTVCAESLKTHLDRLEEVTNESGYVDVLTLLRRVMLDTSNTLFLRIPLDESAIVVKIQGYFDAWQALLIKPDIFFKISWLYKKYEKSVKDLKDAIEVLIAEKRRRISTEEKLEECMDFATELILAEKRGDLTRENVNQCILEMLIAAPDTMSVSLFFMLFLIAKHPNVEEAIIKEIQTVIGERDIKIDDIQKLKVMENFIYESMRYQPVVDLVMRKALEDDVIDGYPVKKGTNIILNIGRMHRLEFFPKPNEFTLENFAKNVPYRYFQPFGFGPRGCAGKYIAMVMMKAILVTLLRRFHVKTLQGQCVESIQKIHDLSLHPDETKNMLEMIFTPRNSDRCLEH'
        }],
    }]

    hit = _pick_best_pdb_hit(hits[0], hits[1])
    eq_(hit, hits[1])


@patch('hope.domain.method.blacklist_has_entry')
def test_skip_blacklisted(mock_blacklist_has_entry):

    # Only fields required in test are included in the hits below.
    hits = [{
        'id': '1CRN',
        'hit_type': 'STRUCTURE',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 1,
            'subjectStart': 1,
            'bitScore': 105.0,
            'queryAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'identity': 46,
            'midline': 'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN',
            'subjectAlignment':
                'TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN'}
        ],
    }, {
        'id': '3SZS',
        'hit_type': 'TEMPLATE',
        'sequenceId': 'G',
        'hsps': [{
            'queryStart': 1,
            'subjectStart': 2,
            'bitScore': 38.0,
            'queryAlignment': 'TCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDY',
            'identity': 14,
            'midline': '+CC + +AR+ +N CR  G  +  C     CI +   TCP  +',
            'subjectAlignment': 'SCCRNTLARNCYNACRFTGGSQPTCGILCDCIHVTTTTCPSSHPS'
        }],
    }]

    def is_1crn(pdbid):
        return pdbid.lower() == '1crn'
    mock_blacklist_has_entry.side_effect = is_1crn

    ok_(not _not_in_blacklist(hits[0]))
    ok_(_not_in_blacklist(hits[1]))


def test_skip_unaligned():

    # Only fields required in test are included in the hits below.
    hits = [{
        'id': '2gf9',
        'sequenceId': 'A',
        'hsps': [{
            'queryStart': 10,
            'queryAlignment': "KILIIGESGVGKSSLLLRFTDDTFDPELAATIGVDFKVKTISVDGNKAKLAIWVTLHQQTANFFLKSQIGNSPILKWAMWQYDTAGQERFRTLTPSYYRGAQGVILVYDVTRRDTFVKLDNWLNELETYCTRNDIVNMLVGNKIDKEN-REVDRNEGLKFARKHSMLFIEASAKTCDGVQCAFEELVEKIIQ",
            'subjectStart': 11,
            'subjectAlignment': "KLLLIGNSSVGKTSFLFRYADDSFTPAFVSTVGIDFKVKT-------------VYRHDKRIK--L-------QI-----W--DTAGQERYRTITTAYYRGAMGFLLMYDIANQESFAAVQDWATQIKTYSWDNAQV-ILVGNKCDLEDERVVPAEDGRRLADDLGFEFFEASAKENINVKQVFERLVDVICE"
        }]
    }]

    ok_(not _is_position_inside_alignment(70, hits[0]))


@patch("hope.domain.method._not_in_blacklist")
def test_kcnj10(mock_blacklist):

    mock_blacklist.return_value = True

    af_hits = [
        {
            'id': 'P78508-F1',
            'sequenceId': 'A',
            'title': 'gnl|alphafold-human|P78508-F1|A alphafold v2.0 prediction for atp-sensitive inward rectifier potassium channel 10 (p78508) (01-JUL-21 ); atp-sensitive inward rectifier potassium channel 10;',
            'hsps': [
                {
                    'score': 1936,
                    'bitScore': 750.0,
                    'expect': 0.0,
                    'queryStart': 1,
                    'subjectStart': 1,
                    'identity': 379,
                    'positive': 379,
                    'gaps': 0,
                    'subjectLength': 379,
                    'queryAlignment': 'MTSVAKVYYSQTTQTESRPLMGPGIRRRRVLTKDGRSNVRMEHIADKRFLYLKDLWTTFIDMQWRYKLLLFSATFAGTWFLFGVVWYLVAVAHGDLLELDPPANHTPCVVQVHTLTGAFLFSLESQTTIGYGFRYISEECPLAIVLLIAQLVLTTILEIFITGTFLAKIARPKKRAETIRFSQHAVVASHNGKPCLMIRVANMRKSLLIGCQVTGKLLQTHQTKEGENIRLNQVNVTFQVDTASDSPFLILPLTFYHVVDETSPLKDLPLRSGEGDFELVLILSGTVESTSATCQVRTSYLPEEILWGYEFTPAISLSASGKYIADFSLFDQVVKVASPSGLRDSTVRYGDPEKLKLEESLREQAEKEGSALSVRISNV',
                    'midline': 'MTSVAKVYYSQTTQTESRPLMGPGIRRRRVLTKDGRSNVRMEHIADKRFLYLKDLWTTFIDMQWRYKLLLFSATFAGTWFLFGVVWYLVAVAHGDLLELDPPANHTPCVVQVHTLTGAFLFSLESQTTIGYGFRYISEECPLAIVLLIAQLVLTTILEIFITGTFLAKIARPKKRAETIRFSQHAVVASHNGKPCLMIRVANMRKSLLIGCQVTGKLLQTHQTKEGENIRLNQVNVTFQVDTASDSPFLILPLTFYHVVDETSPLKDLPLRSGEGDFELVLILSGTVESTSATCQVRTSYLPEEILWGYEFTPAISLSASGKYIADFSLFDQVVKVASPSGLRDSTVRYGDPEKLKLEESLREQAEKEGSALSVRISNV',
                    'subjectAlignment': 'MTSVAKVYYSQTTQTESRPLMGPGIRRRRVLTKDGRSNVRMEHIADKRFLYLKDLWTTFIDMQWRYKLLLFSATFAGTWFLFGVVWYLVAVAHGDLLELDPPANHTPCVVQVHTLTGAFLFSLESQTTIGYGFRYISEECPLAIVLLIAQLVLTTILEIFITGTFLAKIARPKKRAETIRFSQHAVVASHNGKPCLMIRVANMRKSLLIGCQVTGKLLQTHQTKEGENIRLNQVNVTFQVDTASDSPFLILPLTFYHVVDETSPLKDLPLRSGEGDFELVLILSGTVESTSATCQVRTSYLPEEILWGYEFTPAISLSASGKYIADFSLFDQVVKVASPSGLRDSTVRYGDPEKLKLEESLREQAEKEGSALSVRISNV',
                },
            ],
        },
    ]

    best = select_best_af_pdb(af_hits, 140)
    ok_(best is not None)
