import datetime
import logging
from unittest.mock import patch
import bson

from uuid import uuid4
from nose.tools import ok_, eq_, with_setup

from hope import tasks as t
from hope.settings import MONGODB_URI
from hope.domain.factory import make_report, make_sequence
from hope.factory import create_app, create_celery_app
from hope.storage import storage
from hope.controllers.report import create_report
from hope.models.structure import PdbStructureRepresentation
from hope.services.types import ServiceError, RestartWorkflowError
from hope.domain.types import StructuralAlignmentError
from hope.services.mrs import mrs_blast
from hope.services.helpers.cache import cache_manager as cm
from hope.services.esp import esp
from hope import settings

_log = logging.getLogger(__name__)


def setup():
    flask_app = create_app({'TESTING': True,
                            'CELERY_ALWAYS_EAGER': True,
                            'DSSP_ROOT': '/dssp/',
                            'DSSP_REDO_ROOT': '/dssp_redo/',
                            'HSSP_ROOT': '/hssp/',
                            'HSSP_STO_ROOT': '/hssp3/'})
    create_celery_app(flask_app)
    storage.db_name = 'test_{}'.format(uuid4().hex)
    storage.uri = MONGODB_URI
    storage.connect()
    mrs_blast.wsdl_url = settings.MRS_BLAST_WSDL_URL
    mrs_blast.endpoint_url = settings.MRS_BLAST_ENDPOINT_URL
    esp.output_dir = settings.ESP_OUTPUT_DIR
    esp.url = settings.ESP_URL


def teardown():
    storage.remove('reports', {})
    storage.remove('sequences', {})
    storage.remove('features', {})
    storage.remove('blacklisted', {})


@with_setup(setup, teardown)
@patch('hope.storage.Gateway.insert_features')
def test_interpro(mock_insert_features):
    report_id = bson.objectid.ObjectId(b'not-a-report')

    def check_features(features, source_id, report_id):
        ok_(len(features) > 0)
    mock_insert_features.side_effect = check_features

    t.get_interpro_features(report_id,
                            "MELAALCRWGLLLALLPPGAASTQVCTGTDMKLRLPASPETHLDMLRHLYQGCQVVQGNLELTYLPTNASLSFLQDIQEVQGYVLIAHNQVRQVPLQRLRIVRGTQLFEDNYALAVLDNGDPLNNTTPVTGASPGGLRELQLRSLTEILKGGVLIQRNPQLCYQDTILWKDIFHKNNQLALTLIDTNRSRACHPCSPMCKGSRCWGESSEDCQSLTRTVCAGGCARCKGPLPTDCCHEQCAAGCTGPKHSDCLACLHFNHSGICELHCPALVTYNTDTFESMPNPEGRYTFGASCVTACPYNYLSTDVGSCTLVCPLHNQEVTAEDGTQRCEKCSKPCARVCYGLGMEHLREVRAVTSANIQEFAGCKKIFGSLAFLPESFDGDPASNTAPLQPEQLQVFETLEEITGYLYISAWPDSLPDLSVFQNLQVIRGRILHNGAYSLTLQGLGISWLGLRSLRELGSGLALIHHNTHLCFVHTVPWDQLFRNPHQALLHTANRPEDECVGEGLACHQLCARGHCWGPGPTQCVNCSQFLRGQECVEECRVLQGLPREYVNARHCLPCHPECQPQNGSVTCFGPEADQCVACAHYKDPPFCVARCPSGVKPDLSYMPIWKFPDEEGACQPCPINCTHSCVDLDDKGCPAEQRASPLTSIISAVVGILLVVVLGVVFGILIKRRQQKIRKYTMRRLLQETELVEPLTPSGAMPNQAQMRILKETELRKVKVLGSGAFGTVYKGIWIPDGENVKIPVAIKVLRENTSPKANKEILDEAYVMAGVGSPYVSRLLGICLTSTVQLVTQLMPYGCLLDHVRENRGRLGSQDLLNWCMQIAKGMSYLEDVRLVHRDLAARNVLVKSPNHVKITDFGLARLLDIDETEYHADGGKVPIKWMALESILRRRFTHQSDVWSYGVTVWELMTFGAKPYDGIPAREIPDLLEKGERLPQPPICTIDVYMIMVKCWMIDSECRPRFRELVSEFSRMARDPQRFVVIQNEDLGPASPLDSTFYRSLLEDDDMGDLVDAEEYLVPQQGFFCPDPAPGAGGMVHHRHRSSSTRSGGGDLTLGLEPSEEEAPRSPLAPSEGAGSDVFDGDLGMGAAKGLQSLPTHDPSPLQRYSEDPTVPLPSETDGYVAPLTCSPQPEYVNQPDVRPQPPSPREGPLPAARPAGATLERPKTLSPGKNGVVKDVFAFGGAVENPEYLTPQGGAAPQPHPPPAFSPAFDNLYYWDQDPPERGAPPSTFKGTPTAENPEYLGLDVPV")


@patch('traceback.format_tb')
@with_setup(setup, teardown)
def test_failure_handler(mock_tb):

    mock_tb.return_value = []

    task_id = 'this_is_a_test'
    storage.insert('reports', {'tasks': [{'id': task_id, 'name': 'test'}], 'workflow_id': None})

    t.task_failure_handler(task_id, ServiceError('test'), traceback=None)

    report = storage.find_one('reports', {'tasks.id': task_id})
    eq_(report['tasks'][0]['error'], "service_error")


@with_setup(setup, teardown)
def test_blast_pdb_hydrolase():
    result = t.blast_pdb("fake-id",
"MSRIEKMSILGVRSFGIEDKDKQIITFFSPLTILVGPNGAGKTTIIECLKYICTGDFPPGTKGNTFVHDPKV" +
"AQETDVRAQIRLQFRDVNGELIAVQRSMVCTQKSKKTEFKTLEGVITRTKHGEKVSLSSKCAEIDREMISSL" +
"GVSKAVLNNVIFCHQEDSNWPLSEGKALKQKFDEIFSATRYIKALETLRQVRQTQGQKVKEYQMELKYLKQY" +
"KEKACEIRDQITSKEAQLTSSKEIVKSYENELDPLKNRLKEIEHNLSKIMKLDNEIKALDSRKKQMEKDNSE" +
"LEEKMEKVFQGTDEQLNDLYHNHQRTVREKERKLVDCHRELEKLNKESRLLNQEKSELLVEQGRLQLQADRH" +
"QEHIRARDSLIQSLATQLELDGFERGPFSERQIKNFHKLVRERQEGEAKTANQLMNDFAEKETLKQKQIDEI" +
"RDKKTGLGRIIELKSEILSKKQNELKNVKYELQQLEGSSDRILELDQELIKAERELSKAEKNSNVETLKMEV" +
"ISLQNEKADLDRTLRKLDQEMEQLNHHTTTRTQMEMLTKDKADKDEQIRKIKSRHSDELTSLLGYFPNKKQL" +
"EDWLHSKSKEINQTRDRLAKLNKELASSEQNKNHINNELKRKEEQLSSYEDKLFDVCGSQDFESDLDRLKEE" +
"IEKSSKQRAMLAGATAVYSQFITQLTDENQSCCPVCQRVFQTEAELQEVISDLQSKLRLAPDKLKSTESELK" +
"KKEKRRDEMLGLVPMRQSIIDLKEKEIPELRNKLQNVNRDIQRLKNDIEEQETLLGTIMPEEESAKVCLTDV" +
"TIMERFQMELKDVERKIAQQAAKLQGIDLDRTVQQVNQEKQEKQHKLDTVSSKIELNRKLIQDQQEQIQHLK" +
"STTNELKSEKLQISTNLQRRQQLEEQTVELSTEVQSLYREIKDAKEQVSPLETTLEKFQQEKEELINKKNTS" +
"NKIAQDKLNDIKEKVKNIHGYMKDIENYIQDGKDDYKKQKETELNKVIAQLSECEKHKEKINEDMRLMRQDI" +
"DTQKIQERWLQDNLTLRKRNEELKEVEEERKQHLKEMGQMQVLQMKSEHQKLEENIDNIKRNHNLALGRQKG" +
"YEEEIIHFKKELREPQFRDAEEKYREMMIVMRTTELVNKDLDIYYKTLDQAIMKFHSMKMEEINKIIRDLWR" +
"STYRGQDIEYIEIRSDADENVSASDKRRNYNYRVVMLKGDTALDMRGRCSAGQKVLASLIIRLALAETFCLN" +
"CGIIALDEPTTNLDRENIESLAHALVEIIKSRSQQRNFQLLVITHDEDFVELLGRSEYVEKFYRIKKNIDQC" +
"SEIVKCSVSSLGFNVH", 1184)
    ok_(result is not None)


@with_setup(setup, teardown)
def test_blast_pdb_thrombospondin():
    result = t.blast_pdb("fake-id",
"MGLAWGLGVLFLMHVCGTNRIPESGGDNSVFDIFELTGAARKGSGRRLVKGPDPSSPAFRIEDANLIPPVPD" +
"DKFQDLVDAVRAEKGFLLLASLRQMKKTRGTLLALERKDHSGQVFSVVSNGKAGTLDLSLTVQGKQHVVSVE" +
"EALLATGQWKSITLFVQEDRAQLYIDCEKMENAELDVPIQSVFTRDLASIARLRIAKGGVNDNFQGVLQNVR" +
"FVFGTTPEDILRNKGCSSSTSVLLTLDNNVVNGSSPAIRTNYIGHKTKDLQAICGISCDELSSMVLELRGLR" +
"TIVTTLQDSIRKVTEENKELANELRRPPLCYHNGVQYRNNEEWTVDSCTECHCQNSVTICKKVSCPIMPCSN" +
"ATVPDGECCPRCWPSDSADDGWSPWSEWTSCSTSCGNGIQQRGRSCDSLNNRCEGSSVQTRTCHIQECDKRF" +
"KQDGGWSHWSPWSSCSVTCGDGVITRIRLCNSPSPQMNGKPCEGEARETKACKKDACPINGGWGPWSPWDIC" +
"SVTCGGGVQKRSRLCNNPTPQFGGKDCVGDVTENQICNKQDCPIDGCLSNPCFAGVKCTSYPDGSWKCGACP" +
"PGYSGNGIQCTDVDECKEVPDACFNHNGEHRCENTDPGYNCLPCPPRFTGSQPFGQGVEHATANKQVCKPRN" +
"PCTDGTHDCNKNAKCNYLGHYSDPMYRCECKPGYAGNGIICGEDTDLDGWPNENLVCVANATYHCKKDNCPN" +
"LPNSGQEDYDKDGIGDACDDDDDNDKIPDDRDNCPFHYNPAQYDYDRDDVGDRCDNCPYNHNPDQADTDNNG" +
"EGDACAADIDGDGILNERDNCQYVYNVDQRDTDMDGVGDQCDNCPLEHNPDQLDSDSDRIGDTCDNNQDIDE" +
"DGHQNNLDNCPYVPNANQADHDKDGKGDACDHDDDNDGIPDDKDNCRLVPNPDQKDSDGDGRGDACKDDFDH" +
"DSVPDIDDICPENVDISETDFRRFQMIPLDPKGTSQNDPNWVVRHQGKELVQTVNCDPGLAVGYDEFNAVDF" +
"SGTFFINTERDDDYAGFVFGYQSSSRFYVVMWKQVTQSYWDTNPTRAQGYSGLSVKVVNSTTGPGEHLRNAL" +
"WHTGNTPGQVRTLWHDPRHIGWKDFTAYRWRLSHRPKTGFIRVVMYEGKKIMADSGPIYDKTYAGGRLGLFV" +
"FSQEMVFFSDLKYECRDP", 816)
    ok_(result is not None)
    ok_(result['id'].upper() != '1UX6')


@with_setup(setup, teardown)
@patch('hope.domain.sequence.providers.user.UserSequenceProvider.get_sequence')
def test_tasks_no_blast_hit(mock_get_sequence):
    """
    Tests that tasks that use blast hits check correctly for None.
    """
    report_id = bson.objectid.ObjectId(b'not-a-report')
    sequence = 'FAKESEQUENCE'
    mock_get_sequence.return_value = sequence

    result = t.get_structure_features([None], report_id, sequence, 8)
    eq_(result, None)

    result = t.get_uniprot_features([None], report_id)
    eq_(result, None)
    result = t.get_reprof_features([None], report_id)
    eq_(result, None)
    result = t.get_pisa_features([None], report_id)
    eq_(result, None)
    result = t.get_esp_features([None], report_id)
    eq_(result, None)
    result = t.get_hssp_features(None, report_id)
    eq_(result, None)

    t.create_stills(None, report_id, 10, 'P')
    t.create_movies(None, report_id, 10, 'P')


@with_setup(setup, teardown)
def test_restart_stale_reports():
    report = make_report("AMELK", 5, "G", None, None, None)
    report['created_on'] = datetime.datetime.now() - datetime.timedelta(days=10)

    t.restart_stale_reports()

@with_setup(setup, teardown)
def test_remove_old_reports():
    report1 = make_report("AMELK", 5, "G", None, None, None)
    report1['created_on'] = report1['created_on'] - datetime.timedelta(days=29)
    report2 = make_report("AMELK", 5, "G", None, None, None)
    report2['created_on'] = report2['created_on'] - datetime.timedelta(days=30)
    report3 = make_report("AMELK", 5, "G", None, None, None)
    report3['created_on'] = report3['created_on'] - datetime.timedelta(days=31)

    storage.insert('reports', [report1, report2, report3])
    eq_(len(storage.find('reports', {})), 3)

    t.remove_old_reports()

    eq_(len(storage.find('reports', {})), 1)


@with_setup(setup, teardown)
def test_blast_no_calpha_only():
    result = t.blast_pdb("fake-id",
"MMSFVQKGSWLLLALLHPTIILAQQEAVEGGCSHLGQSYADRDVWKPEPCQICVCDSGSVLCDDIICDDQEL" +
"DCPNPEIPFGECCAVCPQPPTAPTRPPNGQGPQGPKGDPGPPGIPGRNGDPGIPGQPGSPGSPGPPGICESC" +
"PTGPQNYSPQYDSYDVKSGVAVGGLAGYPGPAGPPGPPGPPGTSGHPGSPGSPGYQGPPGEPGQAGPSGPPG" +
"PPGAIGPSGPAGKDGESGRPGRPGERGLPGPPGIKGPAGIPGFPGMKGHRGFDGRNGEKGETGAPGLKGENG" +
"LPGENGAPGPMGPRGAPGERGRPGLPGAAGARGNDGARGSDGQPGPPGPPGTAGFPGSPGAKGEVGPAGSPG" +
"SNGAPGQRGEPGPQGHAGAQGPPGPPGINGSPGGKGEMGPAGIPGAPGLMGARGPPGPAGANGAPGLRGGAG" +
"EPGKNGAKGEPGPRGERGEAGIPGVPGAKGEDGKDGSPGEPGANGLPGAAGERGAPGFRGPAGPNGIPGEKG" +
"PAGERGAPGPAGPRGAAGEPGRDGVPGGPGMRGMPGSPGGPGSDGKPGPPGSQGESGRPGPPGPSGPRGQPG" +
"VMGFPGPKGNDGAPGKNGERGGPGGPGPQGPPGKNGETGPQGPPGPTGPGGDKGDTGPPGPQGLQGLPGTGG" +
"PPGENGKPGEPGPKGDAGAPGAPGGKGDAGAPGERGPPGLAGAPGLRGGAGPPGPEGGKGAAGPPGPPGAAG" +
"TPGLQGMPGERGGLGSPGPKGDKGEPGGPGADGVPGKDGPRGPTGPIGPPGPAGQPGDKGEGGAPGLPGIAG" +
"PRGSPGERGETGPPGPAGFPGAPGQNGEPGGKGERGAPGEKGEGGPPGVAGPPGGSGPAGPPGPQGVKGERG" +
"SPGGPGAAGFPGARGLPGPPGSNGNPGPPGPSGSPGKDGPPGPAGNTGAPGSPGVSGPKGDAGQPGEKGSPG" +
"AQGPPGAPGPLGIAGITGARGLAGPPGMPGPRGSPGPQGVKGESGKPGANGLSGERGPPGPQGLPGLAGTAG" +
"EPGRDGNPGSDGLPGRDGSPGGKGDRGENGSPGAPGAPGHPGPPGPVGPAGKSGDRGESGPAGPAGAPGPAG" +
"SRGAPGPQGPRGDKGETGERGAAGIKGHRGFPGNPGAPGSPGPAGQQGAIGSPGPAGPRGPVGPSGPPGKDG" +
"TSGHPGPIGPPGPRGNRGERGSEGSPGHPGQPGPPGPPGAPGPCCGGVGAAAIAGIGGEKAGGFAPYYGDEP" +
"MDFKINTDEIMTSLKSVNGQIESLISPDGSRKNPARNCRDLKFCHPELKSGEYWVDPNQGCKLDAIKVFCNM" +
"ETGETCISANPLNVPRKHWWTDSSAEKKHVWFGESMDGGFQFSYGNPELPEDVLDVQLAFLRLLSSRASQNI" +
"TYHCKNSIAYMDQASGNVKKALKLMGSNEGEFKAEGNSKFTYTVLEDGCTKHTGEWSKTVFEYRTRKAVRLP" +
"IVDIAPYDIGGPDQEFGVDVGPVCF", 1000)
    ok_(result is None or result['id'].lower() != '3hqv')


@with_setup(setup, teardown)
@patch('hope.tasks.blacklist_add_entry')
@patch('hope.storage.storage.find_one')
@patch('hope.storage.storage.update')
@patch('bson.objectid.ObjectId.__init__')
@patch('hope.domain.imager.create_stills')
def test_blacklisting(mock_create_stills,
                      mock_objectid, mock_update, mock_find_one, mock_add):

    report_id = 'fake-id'
    position = 268
    mutant = 'A'

    def fake_init(self):
        pass
    mock_objectid.side_effect = fake_init

    def fake_update(a1, a2, a3):
        pass
    mock_update.side_effect = fake_update

    mock_create_stills.side_effect = \
        ServiceError("has more bonds than this chemical element can form")

    def fake_find_one(collection, selection):
        if collection == 'reports':
            return {'sequence': "MEAARPSGSWNGALCRLLLLTLAILI" +
"FASDACKNVTLHVPSKLDAEKLVGRVNLKECFTAANLIHSSDPDFQILEDGSVYTTNTILLSSEKRSFTILL" +
"SNTEN" +
"QEKKKIFVFLEHQTKVLKKRHTKEKVLRRAKRRWAPIPCSMLENSLGPFPLFLQQVQSDTAQNYTIYYSIRG" +
"PGVDQEPRNLFYVERDTGNLYCTRPVDREQYESFEIIAFATTPDGYTPELPLPLIIKIEDENDNYPIFTEET" +
"YTFTIFENCRVGTTVGQVCATDKDEPDTMHTRLKYSIIGQVPPSPTLFSMHPTTGVITTTSSQLDRELIDKY" +
"QLKIKVQDMDGQYFGLQTTSTCIINIDDVNDHLPTFTRTSYVTSVEENTVDVEILRVTVEDKDLVNTANWRA" +
"NYTILKGNENGNFKIVTDAKTNEGVLCVVKPLNYEEKQQMILQIGVVNEAPFSREASPRSAMSTATVTVNVE" +
"DQDEGPECNPPIQTVRMKENAEVGTTSNGYKAYDPETRSSSGIRYKKLTDPTGWVTIDENTGSIKVFRSLDR" +
"EAETIKNGIYNITVLASDQGGRTCTGTLGIILQDVNDNSPFIPKKTVIICKPTMSSAEIVAVDPDEPIHGPP" +
"FDFSLESSTSEVQRMWRLKAINDTAARLSYQNDPPFGSYVVPITVRDRLGMSSVTSLDVTLCDCITENDCTH" +
"RVDPRIGGGGVQLGKWAILAILLGIALLFCILFTLVCGASGTSKQPKVIPDDLAQQNLIVSNTEAPGDDKVY" +
"SANGFTTQTVGASAQGVCGTVGSGIKNGGQETIEMVKGGHQTSESCRGAGHHHTLDSCRGGHTEVDNCRYTY" +
"SEWHSFTQPRLGEKVYLCNQDENHKHAQDYVLTYNYEGRGSVAGSVGCCSERQEEDGLEFLDNLEPKFRTLA" +
"EACMKR", '_id': report_id, 'position': position, 'mutant': mutant}
        else:
            return None
    mock_find_one.side_effect = fake_find_one

    representation = PdbStructureRepresentation('5ERP', 'A')
    try:
        t.create_stills(representation, report_id, position, mutant)
    except RestartWorkflowError:
        pass

    ok_(mock_add.called)


@with_setup(setup, teardown)
def test_blast_swissprot_uniprot():

    result = t.blast_swissprot_uniprot('fake-id',
"MAAPGGRSEPPQLPEYSCSYMVSRPVYSELAFQQQHERRLQERKTLRESLAKCCSCSRKRAFGVLKTLVPIL" +
"EWLPKYRVKEWLLSDVISGVSTGLVATLQGMAYALLAAVPVGYGLYSAFFPILTYFIFGTSRHISVGPFPVV" +
"SLMVGSVVLSMAPDEHFLVSSSNGTVLNTTMIDTAARDTARVLIASALTLLVGIIQLIFGGLQIGFIVRYLA" +
"DPLVGGFTTAAAFQVLVSQLKIVLNVSTKNYNGVLSIIYTLVEIFQNIGDTNLADFTAGLLTIVVCMAVKEL" +
"NDRFRHKIPVPIPIEVIVTIIATAISYGANLEKNYNAGIVKSIPRGFLPPELPPVSLFSEMLAASFSIAVVA" +
"YAIAVSVGKVYATKYDYTIDGNQEFIAFGISNIFSGFFSCFVATTALSRTAVQESTGGKTQVAGIISAAIVM" +
"IAILALGKLLEPLQKSVLAAVVIANLKGMFMQLCDIPRLWRQNKIDAVIWVFTCIVSIILGLDLGLLAGLIF" +
"GLLTVVLRVQFPSWNGLGSIPSTDIYKSTKNYKNIEEPQGVKILRFSSPIFYGNVDGFKKCIKSTVGFDAIR" +
"VYNKRLKALRKIQKLIKSGQLRATKNGIISDAVSTNNAFEPDEDIEDLEELDIPTKEIEIQVDWNSELPVKV" +
"NVPKVPIHSLVLDCGAISFLDVVGVRSLRVIVKEFQRIDVNVYFASLQDYVIEKLEQCGFFDDNIRKDTFFL" +
"TVHDAILYLQNQVKSQEGQGSILETITLIQDCKDTLELIETELTEEELDVQDEAMRTLAS",  497)

    ok_(result is not None)


@with_setup(setup, teardown)
@patch('hope.domain.imager.create_stills')
@patch('hope.controllers.report.recreate_report')
@patch('hope.storage.storage.find_one')
def test_recreate_on_error_structure(mock_find_one,
                                     mock_recreate_report,
                                     mock_create_stills):

    report_id = bson.objectid.ObjectId(b'this-is-fake')
    task_id = 'fake-task-id'
    position = 10
    mutant = 'W'
    report = {'_id': report_id,
              'tasks': [{'id': task_id, 'name': 'create_stills'}],
              'sequence': "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN",
              'position': position,
              'mutant': mutant}

    mock_create_stills.side_effect = ServiceError("has more bonds than this chemical element can form")

    def fake_find_one(collection, selection):
        if collection == 'reports':
            return report
        else:
            return None
    mock_find_one.side_effect = fake_find_one

    def do_nothing(*args, **kwargs):
        pass
    mock_recreate_report.side_effect = do_nothing

    representation = PdbStructureRepresentation('1crn', 'A')
    try:
        t.create_stills(representation, report_id, position, mutant)
    except RestartWorkflowError as e:
        t.task_failure_handler('fake-task-id', e)


    ok_(mock_recreate_report.called_once_with(report))


@with_setup(setup, teardown)
@patch('hope.storage.storage.find_one')
@patch('hope.storage.storage.update')
def test_throws_alignment_error(mock_update, mock_find_one):
    mock_update.return_value = None
    mock_find_one.return_value = {
        'sequence': "SPSNTDYPGPHSFDVSFQQSSTAKSATWTYSTELKKLYCQIAKTCPI" +
                    "QIKVMTPPPQGAVIRAMPVYKKAEHVTEVVKRCPNHELSREFNEGQI" +
                    "APPSHLIRVEGNSHAQYVEDPITGRQSVLVPYEPPQVGTEFTTVLYN" +
                    "FMCNSSCVGGMNRRPILIIVTLETRDGQVLGRRCFEARICACPGRDR" +
                    "KADEDSIMASPSNTDYPGPHSFDVSFQSATWTYSTELKKLYCQIAKT" +
                    "CPIQIKVMTPPPQGAVIRAMPVYKKAEHVTEVVKRCPNHELSREFNE" +
                    "GQIAPPSHLIRVEGNSHAQYVEDPITGRQSVLVPYEPPQVGTEFTTV" +
                    "LYNFMCNSSCVGGMNRRPILIIVTLETRDGQVLGRRCFEARICACPG" +
                    "RDRKADEDSIRKASPSNTDYPGPHSFDVSFQQSSTAKSATWTYSTEL" +
                    "KKLYCQIAKTCPIQIKVMTPPPQGAVIRAMPVYKKAEHVTEVVKRCP" +
                    "NHELSREFNEGQIAPPSHLIRVEGNSHAQYVEDPITGRQSVLVPYEP" +
                    "PQVGTEFTTVLYNFMCNSSCVGGMNRRPILIIVTLETRDGQVLGRRC" +
                    "FEARICACPGRDRKADEDSIMASPSNTDYPGPHSFDVSFQATWTYST" +
                    "ELKKLYCQIAKTCPIQIKVMTPPPQGAVIRAMPVYKKAEHVTEVVKR" +
                    "CPNHELSREFNEGQIAPPSHLIRVEGNSHAQYVEDPITGRQSVLVPY" +
                    "EPPQVGTEFTTVLYNFMCNSSCVGGMNRRPILIIVTLETRDGQVLGR" +
                    "RCFEARICACPGRDRKADEDSI"
    }

    representation = PdbStructureRepresentation('3QYN', 'A')

    t.create_stills(representation, bson.objectid.ObjectId(b'this-is-fake'), 208, 'A')


@with_setup(setup, teardown)
@patch('hope.storage.Gateway.insert_features')
@patch('hope.domain.sequence.providers.user.UserSequenceProvider.get_sequence')
def test_get_esp_features(mock_get_sequence, mock_insert_features):

    sequence = """
MSVISILPLASKSCLYKSLMSSTHELKALCRPIATLGMCRRGKSVMASKSTSLTTAVSDD
GVQRRIGDHHSNLWDDNFIQSLSSPYGASSYGERAERLIGEVKEIFNSLSRTDGELVSHV
DDLLQHLSMVDNVERLGIDRHFQTEIKVSLDYVYSYWSEKGIGSGRDIVCTDLNTTALGF
RILRLHGYTVFPDVFEHFKDQMGRIACSDNHTERQISSILNLFRASLIAFPGEKVMEEAE
IFSATYLKEALQTIPVSSLSQEIQYVLQYRWHSNLPRLEARTYIDILQENTKNQMLDVNT
KKVLELAKLEFNIFHSLQQNELKSVSRWWKESGFPDLNFIRHRHVEFYTLVSGIDMEPKH
CTFRLSFVKMCHLITVLDDMYDTFGTIDELRLFTAAVKRWDPSTTECLPEYMKGVYTVLY
ETVNEMAQEAQKSQGRDTLSYVRQALEAYIGAYHKEAEWISSGYLPTFDEYFENGKVSSG
HRIATLQPTFMLDIPFPHHVLQEIDFPSKFNDFACSILRLRGDTRCYQADRARGEEASCI
SCYMKDNPGSTQEDALNHINNMIEETIKKLNWELLKPDNNVPISSKKHAFDINRGLHHFY
NYRDGYTVASNETKNLVIKTVLEPVPM
""".replace("\n", "")

    def get_sequence(report_id):
        return sequence
    mock_get_sequence.side_effect = get_sequence

    def check_features(features, source, report_id):
        ok_(len(features) > 0)

    mock_insert_features.side_effect = check_features

    blast_hit = {"id": "3CAR1_PICAB", "ac": "Q84SM8"}

    report_id = bson.objectid.ObjectId(b'not-a-report')

    t.get_esp_features(blast_hit, report_id)

    assert mock_insert_features.called

@with_setup(setup, teardown)
@patch('hope.storage.Gateway.insert_features')
@patch('hope.domain.sequence.providers.user.UserSequenceProvider.get_sequence')
def test_get_hssp_features(mock_get_sequence, mock_insert_features):

    sequence = "MAVVAAAAGWLLRLRAAGAEGHWRRLPGAGLARGFLHPAATVEDAAQRRQVAHFTFQPDPEPREYGQTQKMNLFQSVTSALDNSLAKDPTAVIFGEDVAFGGVFRCTVGLRDKYGKDRVFNTPLCEQGIVGFGIGIAVTGATAIAEIQFADYIFPAFDQIVNEAAKYRYRSGDLFNCGSLTIRSPWGCVGHGALYHSQSPEAFFAHCPGIKVVIPRSPFQAKGLLLSCIEDKNPCIFFEPKILYRAAAEEVPIEPYNIPLSQAEVIQEGSDVTLVAWGTQVHVIREVASMAKEKLGVSCEVIDLRTIIPWDVDTICKSVIKTGRLLISHEAPLTGGFASEISSTVQEECFLNLEAPISRVCGYDTPFPHIFEPFYIPDKWKCYDALRKMINY"
    report_id = bson.objectid.ObjectId(b'not-a-report')
    representation = PdbStructureRepresentation('2BFD', 'B')

    def get_sequence(report_id):
        return sequence
    mock_get_sequence.side_effect = get_sequence

    def check_features(features, source, report_id):
        ok_(len(features) > 0)

        if source == 'user':
            ok_(any([f['type_'] == 'PROFILE_HSSP' and f['position'] == 187
                     for f in features]))

    mock_insert_features.side_effect = check_features

    t.get_hssp_features(representation, report_id)


@with_setup(setup, teardown)
@patch('hope.storage.Gateway.insert_features')
def test_get_structure_features(mock_insert_features):
    report_id = bson.objectid.ObjectId(b'not-a-report')

    sequence = "MAVVAAAAGWLLRLRAAGAEGHWRRLPGAGLARGFLHPAATVEDAAQRRQVAHFTFQPDPEPREYGQTQKMNLFQSVTSALDNSLAKDPTAVIFGEDVAFGGVFRCTVGLRDKYGKDRVFNTPLCEQGIVGFGIGIAVTGATAIAEIQFADYIFPAFDQIVNEAAKYRYRSGDLFNCGSLTIRSPWGCVGHGALYHSQSPEAFFAHCPGIKVVIPRSPFQAKGLLLSCIEDKNPCIFFEPKILYRAAAEEVPIEPYNIPLSQAEVIQEGSDVTLVAWGTQVHVIREVASMAKEKLGVSCEVIDLRTIIPWDVDTICKSVIKTGRLLISHEAPLTGGFASEISSTVQEECFLNLEAPISRVCGYDTPFPHIFEPFYIPDKWKCYDALRKMINY"

    repr_ = t.get_structure_features({'hit_type': 'STRUCTURE',
                                      'sequenceId' : 'B',
                                      'id': '2BFD'}, report_id, sequence, 187)

    eq_(repr_.chain, 'B')


@with_setup(setup, teardown)
def test_blast_pdb_oxidoreductase():
    result = t.blast_pdb("fake-id",
                         "MAVVAAAAGWLLRLRAAGAEGHWRRLPGAGLARGFLHPAATVEDAAQRRQVAHFTFQPDPEPREYGQTQKMNLFQSVTSALDNSLAKDPTAVIFGEDVAFGGVFRCTVGLRDKYGKDRVFNTPLCEQGIVGFGIGIAVTGATAIAEIQFADYIFPAFDQIVNEAAKYRYRSGDLFNCGSLTIRSPWGCVGHGALYHSQSPEAFFAHCPGIKVVIPRSPFQAKGLLLSCIEDKNPCIFFEPKILYRAAAEEVPIEPYNIPLSQAEVIQEGSDVTLVAWGTQVHVIREVASMAKEKLGVSCEVIDLRTIIPWDVDTICKSVIKTGRLLISHEAPLTGGFASEISSTVQEECFLNLEAPISRVCGYDTPFPHIFEPFYIPDKWKCYDALRKMINY",
                         187)
    eq_(result['id'].upper(), '2BFD')
    eq_(result['sequenceId'].upper(), 'B')
