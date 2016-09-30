import datetime
from unittest.mock import patch

from nose.tools import eq_, with_setup

from hope.default_settings import MONGODB_URI
from hope.domain.factory import make_report, make_sequence
from hope.factory import create_app, create_celery_app
from hope.storage import storage


def setup():
    flask_app = create_app({'TESTING': True,
                            'CELERY_ALWAYS_EAGER': True,
                            'DSSP_ROOT': '/dssp/',
                            'DSSP_REDO_ROOT': '/dssp_redo/',
                            'HSSP_ROOT': '/hssp/',
                            'HSSP_STO_ROOT': '/hssp3/'})
    create_celery_app(flask_app)

    storage.db_name = 'test'
    storage.uri = MONGODB_URI
    storage.connect()


def teardown():
    storage.remove('reports', {})
    storage.remove('sequences', {})
    storage.remove('features', {})


@patch('hope.tasks.mrs_blast.blast')
@with_setup(setup, teardown)
def test_blast_pdb_entry_not_in_pdbfinder2(mock_mrs_blast):
    mock_mrs_blast.side_effect = Exception(
        "Entry 1abc does not exist in databank pdbfinder2")

    from hope.tasks import blast_pdb
    result = blast_pdb("fake-id", "fake-seq", 10)
    eq_(result, None)


@with_setup(setup, teardown)
def test_tasks_no_blast_hit():
    """
    Tests that tasks that use blast hits check correctly for None.
    """
    from hope.tasks import get_structure_features
    result = get_structure_features([None], 'fake-id', 'fake-seq', 10)
    eq_(result, None)

    from hope.tasks import get_uniprot_features
    result = get_uniprot_features([None], 'fake-id')
    eq_(result, None)

    from hope.tasks import get_reprof_features
    result = get_reprof_features([None], 'fake-id')
    eq_(result, None)

    from hope.tasks import get_pisa_features
    result = get_pisa_features([None], 'fake-id')
    eq_(result, None)

    from hope.tasks import get_esp_features
    result = get_esp_features([None], 'fake-id')
    eq_(result, None)

    from hope.tasks import get_hssp_features
    result = get_hssp_features([None], 'fake-id')
    eq_(result, None)

    from hope.tasks import create_stills
    create_stills([None], 'fake-id', 10, 'P')

    from hope.tasks import create_movies
    create_movies([None], 'fake-id', 10, 'P')


@with_setup(setup, teardown)
def test_remove_old_reports():
    report1 = make_report("AMELK", 5, "G")
    report1['created_on'] = report1['created_on'] - datetime.timedelta(days=29)
    report2 = make_report("AMELK", 5, "G")
    report2['created_on'] = report2['created_on'] - datetime.timedelta(days=30)
    report3 = make_report("AMELK", 5, "G")
    report3['created_on'] = report3['created_on'] - datetime.timedelta(days=31)

    storage.insert('reports', [report1, report2, report3])
    eq_(len(storage.find('reports', {})), 3)

    from hope.tasks import remove_old_reports
    remove_old_reports()

    eq_(len(storage.find('reports', {})), 1)


@with_setup(setup, teardown)
def test_get_structure_features_2z0z():
    test_blast_hit = {
        "hit_type": "STRUCTURE",
        "sequenceId": "A",
        "hsps": [
            {
                "queryStart": 1, "bitScore": 394,
                "positive": 194, "subjectStart": 1,
                "subjectLength": 194, "score": 1011,
                "gaps": 0, "expect": 9.158872112842061e-110,
                "midline": "MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYRF" +
                           "LSRAPVAPTEEALRAHLEGLLGEPGRVNWAILFGKEV" +
                           "AGRISVIAPEPEHAKLELGTMLFKPFWGSPANKEAKY" +
                           "LLLRHAFEVLRAERVQFKVDLRNERSQRALEALGAVR" +
                           "EGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVKARLEA" +
                           "RLYGASGNP",
                "queryAlignment": "MWAFPERFEGRHVRLEPLALAHLPAFLRHY" +
                                  "DPEVYRFLSRAPVAPTEEALRAHLEGLLGE" +
                                  "PGRVNWAILFGKEVAGRISVIAPEPEHAKL" +
                                  "ELGTMLFKPFWGSPANKEAKYLLLRHAFEV" +
                                  "LRAERVQFKVDLRNERSQRALEALGAVREG" +
                                  "VLRKNRRLPDGAFRDDVVYSVLKEEWPGVK" +
                                  "ARLEARLYGASGNP",
                "identity": 194,
                "subjectAlignment": "MWAFPERFEGRHVRLEPLALAHLPAFLR" +
                                    "HYDPEVYRFLSRAPVAPTEEALRAHLEG" +
                                    "LLGEPGRVNWAILFGKEVAGRISVIAPE" +
                                    "PEHAKLELGTMLFKPFWGSPANKEAKYL" +
                                    "LLRHAFEVLRAERVQFKVDLRNERSQRA" +
                                    "LEALGAVREGVLRKNRRLPDGAFRDDVV" +
                                    "YSVLKEEWPGVKARLEARLYGASGNP"
                }
            ],
        "id": "2Z0Z",
        "title": "gnl|pdb|2Z0Z|A crystal structure of putative" +
                 " acetyltransferase (TRANSFERASE 07-MAY-07 2Z0Z );" +
                 " putative uncharacterized protein ttha1799;" +
                 " EC: 2.3.1.128"}
    test_sequence = "MWAFPERFEGRHVRLEPLALAHLPAFLRHYDPEVYR" + \
                    "FLSRAPVAPTEEALRAHLEGLLGEPGRVNWAILFGK" + \
                    "EVAGRISVIAPEPEHAKLELGTMLFKPFWGSPANKE" + \
                    "AKYLLLRHAFEVLRAERVQFKVDLRNERSQRALEAL" + \
                    "GAVREGVLRKNRRLPDGAFRDDVVYSVLKEEWPGVK" + \
                    "ARLEARLYGASGNP"
    report = make_report("AMELK", 39, 'R')
    report_id = storage.insert('reports', report)
    user_sequence = make_sequence('2Z0Z', test_sequence, 'user')
    user_sequence['report_id'] = report_id
    pdb_sequence = make_sequence('2Z0Z', test_sequence, 'pdb')
    pdb_sequence['report_id'] = report_id
    user_sequence_id = storage.insert('sequences', user_sequence)
    storage.insert('sequences', pdb_sequence)

    eq_(len(storage.find('reports', {})), 1)
    eq_(len(storage.find('sequences', {})), 2)

    from hope.tasks import get_structure_features
    ac_code, source = get_structure_features(test_blast_hit, report_id,
                                             test_sequence, 39)
    eq_(ac_code, '2Z0Z')
    eq_(source, 'pdb')

    features = storage.find('features', {'sequence_id': user_sequence_id})
    eq_(len(features), 1692)


@with_setup(setup, teardown)
def test_get_structure_features_3im0():
    test_blast_hit = {
        "hit_type": "STRUCTURE",
        "sequenceId": "A",
        "hsps": [
            {
                "queryStart": 1,
                "bitScore": 479,
                "positive": 243,
                "subjectStart": 2,
                "subjectLength": 252,
                "score": 1232,
                "gaps": 0,
                "expect": 3.493751990017262e-135,
                "midline": "NVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVVKAVYDKN" +
                           "SGTSANPGVGGFSFSAVPDGLNKNAITFAWEVFYPKGFDFARGGKH" +
                           "GGTFIGHGAASGYQHSKTGASNRIMWQEKGGVIDYIYPPSDLKQKI" +
                           "PGLDPEGHGIGFFQDDFKNALKYDVWNRIEIGTKMNTFKNGIPQLD" +
                           "GESYVIVNGKKEVLKRINWSRSPDLLISRFDWNTFFGGPLPSPKNQ" +
                           "VAYFTNFQMKKYE",
                "queryAlignment": "NVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVV" +
                                  "KAVYDKNSGTSANPGVGGFSFSAVPDGLNKNAITFAWEV" +
                                  "FYPKGFDFARggkhggtfighgAASGYQHSKTGASNRIM" +
                                  "WQEKGGVIDYIYPPSDLKQKIPGLDPEGHGIGFFQDDFK" +
                                  "NALKYDVWNRIEIGTKMNTFKNGIPQLDGESYVIVNGKK" +
                                  "EVLKRINWSRSPDLLISRFDWNTFFGGPLPSPKNQVAYF" +
                                  "TNFQMKKYE",
                "identity": 243,
                "subjectAlignment": "NVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKR" +
                                    "VVKAVYDKNSGTSANPGVGGFSFSAVPDGLNKNAITF" +
                                    "AWEVFYPKGFDFARGGKHGGTFIGHGAASGYQHSKTG" +
                                    "ASNRIMWQEKGGVIDYIYPPSDLKQKIPGLDPEGHGI" +
                                    "GFFQDDFKNALKYDVWNRIEIGTKMNTFKNGIPQLDG" +
                                    "ESYVIVNGKKEVLKRINWSRSPDLLISRFDWNTFFGG" +
                                    "PLPSPKNQVAYFTNFQMKKYE"
            }
        ],
        "id": "3GNE",
        "title": "gnl|pdb|3GNE|A crystal structure of alginate lyase val-1 " +
                 "from chlorella virus (LYASE 17-MAR-09 3GNE ); val-1; EC: " +
                 "4.2.2.3"
    }
    test_seq_3im0 = "NVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVVKAVYDKNSGTSANP" +\
                    "GVGGFSFSAVPDGLNKNAITFAWEVFYPKGFDFARGGKHGGTFIGHGAASGYQ" +\
                    "HSKTGASNRIMWQEKGGVIDYIYPPSDLKQKIPGLDPEGHGIGFFQDDFKNAL" +\
                    "KYDVWNRIEIGTKMNTFKNGIPQLDGESYVIVNGKKEVLKRINWSRSPDLLIS" +\
                    "RFDWNTFFGGPLPSPKNQVAYFTNFQMKKYE"
    test_seq_3gne = "NVISTLDLNLLTKGGGSWNVDGVNMKKSAVTTFDGKRVVKAVYDKNSGTSANP" +\
                    "GVGGFSFSAVPDGLNKNAITFAWEVFYPKGFDFARGGKHGGTFIGHGAASGYQ" +\
                    "HSKTGASNRIMWQEKGGVIDYIYPPSDLKQKIPGLDPEGHGIGFFQDDFKNAL" +\
                    "KYDVWNRIEIGTKMNTFKNGIPQLDGESYVIVNGKKEVLKRINWSRSPDLLIS" +\
                    "RFDWNTFFGGPLPSPKNQVAYFTNFQMKKYENVISTLDLNLLTKGGGSWNVDG" +\
                    "VNMKKSAVTTFDGKRVVKAVYDKNSGTSANPGVGGFSFSAVPDGLNKNAITFA" +\
                    "WEVFYPKGFDFARGGKHGGTFIGHGAASGYQHSKTGASNRIMWQEKGGVIDYI" +\
                    "YPPSDLKQKIPGLDPEGHGIGFFQDDFKNALKYDVWNRIEIGTKMNTFKNGIP" +\
                    "QLDGESYVIVNGKKEVLKRINWSRSPDLLISRFDWNTFFGGPLPSPKNQVAYF" +\
                    "TNFQMKKY"

    report = make_report(test_seq_3im0, 39, 'R')

    report_id = storage.insert('reports', report)
    user_sequence = make_sequence('3im0', test_seq_3im0, 'user')
    user_sequence['report_id'] = report_id
    pdb_sequence = make_sequence('3gne', test_seq_3gne, 'pdb')
    pdb_sequence['report_id'] = report_id
    user_sequence_id = storage.insert('sequences', user_sequence)
    storage.insert('sequences', pdb_sequence)

    eq_(len(storage.find('reports', {})), 1)
    eq_(len(storage.find('sequences', {})), 2)

    from hope.tasks import get_structure_features
    ac_code, source = get_structure_features(test_blast_hit, report_id,
                                             test_seq_3gne, 94)
    eq_(ac_code, '3GNE')
    eq_(source, 'pdb')

    features = storage.find('features', {
        'sequence_id': user_sequence_id,
        'type_': 'PHI',
        'position': 94,
    })
    eq_(len(features), 1)
    eq_(features[0]['score'], 170.828)

    features = storage.find('features', {
        'sequence_id': user_sequence_id,
        'type_': 'PSI',
        'position': 94,
    })
    eq_(len(features), 1)
    eq_(features[0]['score'], -153.84479999999999)


@with_setup(setup, teardown)
def test_get_structure_features_p00439_s310y():
    test_blast_hit = {
        "hit_type": "STRUCTURE",
        "sequenceId": "A",
        "hsps": [{
            "queryStart": 118,
            "bitScore": 612,
            "positive": 307,
            "subjectStart": 1,
            "subjectLength": 307,
            "score": 1579,
            "gaps": 0,
            "expect": 7.669179169471023e-175,
            "midline": 'VPWFPRTIQELDRFANQILSYGAELDADHPGFKDPVYRARRKQFADIAYNYR' +
                       'HGQPIPRVEYMEEEKKTWGTVFKTLKSLYKTHACYEYNHIFPLLEKYCGFHE' +
                       'DNIPQLEDVSQFLQTCTGFRLRPVAGLLSSRDFLGGLAFRVFHCTQYIRHGS' +
                       'KPMYTPEPDICHELLGHVPLFSDRSFAQFSQEIGLASLGAPDEYIEKLATIY' +
                       'WFTVEFGLCKQGDSIKAYGAGLLSSFGELQYCLSEKPKLLPLELEKTAIQNY' +
                       'TVTEFQPLYYVAESFNDAKEKVRNFAATIPRPFSVRYDPYTQRIEVL',
            "queryAlignment": 'VPWFPRTIQELDRFANQILSYGAELDADHPGFKDPVYRARRKQFA' +
                              'DIAYNYRHGQPIPRVEYMEEEKKTWGTVFKTLKSLYKTHACYEYN' +
                              'HIFPLLEKYCGFHEDNIPQLEDVSQFLQTCTGFRLRPVAGLLSSR' +
                              'DFLGGLAFRVFHCTQYIRHGSKPMYTPEPDICHELLGHVPLFSDR' +
                              'SFAQFSQEIGLASLGAPDEYIEKLATIYWFTVEFGLCKQGDSIKA' +
                              'YGAGLLSSFGELQYCLSEKPKLLPLELEKTAIQNYTVTEFQPLYY' +
                              'VAESFNDAKEKVRNFAATIPRPFSVRYDPYTQRIEVL',
            "identity": 307,
            "subjectAlignment": 'VPWFPRTIQELDRFANQILSYGAELDADHPGFKDPVYRARRKQ' +
                                'FADIAYNYRHGQPIPRVEYMEEEKKTWGTVFKTLKSLYKTHAC' +
                                'YEYNHIFPLLEKYCGFHEDNIPQLEDVSQFLQTCTGFRLRPVA' +
                                'GLLSSRDFLGGLAFRVFHCTQYIRHGSKPMYTPEPDICHELLG' +
                                'HVPLFSDRSFAQFSQEIGLASLGAPDEYIEKLATIYWFTVEFG' +
                                'LCKQGDSIKAYGAGLLSSFGELQYCLSEKPKLLPLELEKTAIQ' +
                                'NYTVTEFQPLYYVAESFNDAKEKVRNFAATIPRPFSVRYDPYT' +
                                'QRIEVL'
        }],
        "id": "1DMW",
        "title": "gnl|pdb|1DMW|A crystal structure of double truncated human" +
                 "phenylalanine hydroxylase with bound " +
                 "7,8-dihydro-l-biopterin (OXIDOREDUCTASE 15-DEC-99 1DMW ); " +
                 "phenylalanine hydroxylase;"
    }
    test_seq_user = 'MSTAVLENPGLGRKLSDFGQETSYIEDNCNQNGAISLIFSLKEEVGALAKVLRLF' +\
                    'EENDVNLTHIESRPSRLKKDEYEFFTHLDKRSLPALTNIIKILRHDIGATVHELS' +\
                    'RDKKKDTVPWFPRTIQELDRFANQILSYGAELDADHPGFKDPVYRARRKQFADIA' +\
                    'YNYRHGQPIPRVEYMEEEKKTWGTVFKTLKSLYKTHACYEYNHIFPLLEKYCGFH' +\
                    'EDNIPQLEDVSQFLQTCTGFRLRPVAGLLSSRDFLGGLAFRVFHCTQYIRHGSKP' +\
                    'MYTPEPDICHELLGHVPLFSDRSFAQFSQEIGLASLGAPDEYIEKLATIYWFTVE' +\
                    'FGLCKQGDSIKAYGAGLLSSFGELQYCLSEKPKLLPLELEKTAIQNYTVTEFQPL' +\
                    'YYVAESFNDAKEKVRNFAATIPRPFSVRYDPYTQRIEVLDNTQQLKILADSINSE' +\
                    'IGILCSALQKIK'
    test_seq_pdb = 'VPWFPRTIQELDRFANQILSYGAELDADHPGFKDPVYRARRKQFADIAYNYRHGQP' +\
                   'IPRVEYMEEEKKTWGTVFKTLKSLYKTHACYEYNHIFPLLEKYCGFHEDNIPQLED' +\
                   'VSQFLQTCTGFRLRPVAGLLSSRDFLGGLAFRVFHCTQYIRHGSKPMYTPEPDICH' +\
                   'ELLGHVPLFSDRSFAQFSQEIGLASLGAPDEYIEKLATIYWFTVEFGLCKQGDSIK' +\
                   'AYGAGLLSSFGELQYCLSEKPKLLPLELEKTAIQNYTVTEFQPLYYVAESFNDAKE' +\
                   'KVRNFAATIPRPFSVRYDPYTQRIEVL'

    report = make_report(test_seq_user, 39, 'R')

    report_id = storage.insert('reports', report)
    user_sequence = make_sequence('p000439', test_seq_user, 'user')
    user_sequence['report_id'] = report_id
    pdb_sequence = make_sequence('1DMW', test_seq_pdb, 'pdb')
    pdb_sequence['report_id'] = report_id
    user_sequence_id = storage.insert('sequences', user_sequence)
    storage.insert('sequences', pdb_sequence)

    eq_(len(storage.find('reports', {})), 1)
    eq_(len(storage.find('sequences', {})), 2)

    from hope.tasks import get_structure_features
    ac_code, source = get_structure_features(test_blast_hit, report_id,
                                             test_seq_user, 310)
    eq_(ac_code, '1DMW')
    eq_(source, 'pdb')

    features = storage.find('features', {
        'sequence_id': user_sequence_id, 'type_': 'HELIX', 'source': 'whatif',
        'beg': {'$lte': 310}, 'end': {'$gte': 310}
    })
    eq_(len(features), 1)

    features = storage.find('features', {
        'sequence_id': user_sequence_id, 'type_': 'TURN', 'source': 'whatif',
        'beg': {'$lte': 310}, 'end': {'$gte': 310}
    })
    eq_(len(features), 0)

    features = storage.aggregate('features', [
        {'$group': {'_id': '$type_', 'number': {'$sum': 1}}}
    ])

    features = {f['_id']: f['number'] for f in features}
    eq_(features['PSI'], 614)
    eq_(features['PHI'], 614)
    eq_(features['SALT_BRIDGE'], 168)
    eq_(features['HELIX'], 30)
    eq_(features['TURN'], 48)
    eq_(features['METAL'], 16)
    eq_(features['SPATIAL'], 2140)
    eq_(features['LIGAND'], 26)
    eq_(features['SOLVENT_ACCESS'], 614)
    eq_(features['HYDROGEN_BOND'], 308)
    eq_(features['STRAND'], 16)
    eq_(features['BACKBONE_HYDROGEN_BOND'], 852)
    eq_(len(storage.find('features', {'sequence_id': user_sequence_id})), 2723)
