from nose.tools import eq_, ok_, with_setup
from mock import patch

from hope.domain.method import (select_best_pdb, select_best_swissprot,
                                _is_position_inside_alignment,
                                _pick_best_pdb_hit, _has_allowed_method,
                                _has_sufficient_length)
from hope.settings import MRS_BLAST_URL, MRS_SEARCH_URL, MONGODB_URI
from hope.services.helpers.cache import cache_manager as cm
from hope.services.mrs import mrs_blast, mrs_search
from hope.storage import storage


def setup():
    cm.disable()
    mrs_blast.url = MRS_BLAST_URL
    mrs_search.url = MRS_SEARCH_URL
    storage.db_name = 'test'
    storage.uri = MONGODB_URI
    storage.connect()


def teardown():
    cm.enable()
    storage.remove('reports', {})
    storage.remove('sequences', {})
    storage.remove('features', {})
    storage.remove('blacklisted', {})


@with_setup(setup, teardown)
def test_has_sufficient_length():
    fake_blast_hit = {'id': '110S'}
    eq_(_has_sufficient_length(fake_blast_hit), False)

    fake_blast_hit = {'id': '1crn'}
    eq_(_has_sufficient_length(fake_blast_hit), True)


@with_setup(setup, teardown)
def test_select_best_pdb_hydrolase():
    blast_result = mrs_blast.blast(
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
"SEIVKCSVSSLGFNVH", "pdbfinder2")
    best = select_best_pdb(blast_result['hits'], 1184)
    ok_('hit_type' in best)

@with_setup(setup, teardown)
def test_select_best_pdb_1crn():
    blast_result = mrs_blast.blast(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN", "pdb")
    best = select_best_pdb(blast_result['hits'], 10)
    ok_('hit_type' in best)


@with_setup(setup, teardown)
def test_select_best_pdb_p22681_904():
    blast_result = mrs_blast.blast(
        "MAGNVKKSSGAGGGSGSGGSGSGGLIGLMKDAFQPHHHHHHHLSPHPPGTVDKKMVEKCWKLMDKVVR" +
        "LCQNPKLALKNSPPYILDLLPDTYQHLRTILSRYEGKMETLGENEYFRVFMENLMKKTKQTISLFKEG" +
        "KERMYEENSQPRRNLTKLSLIFSHMLAELKGIFPSGLFQGDTFRITKADAAEFWRKAFGEKTIVPWKS" +
        "FRQALHEVHPISSGLEAMALKSTIDLTCNDYISVFEFDIFTRLFQPWSSLLRNWNSLAVTHPGYMAFL" +
        "TYDEVKARLQKFIHKPGSYIFRLSCTRLGQWAIGYVTADGNILQTIPHNKPLFQALIDGFREGFYLFP" +
        "DGRNQNPDLTGLCEPTPQDHIKVTQEQYELYCEMGSTFQLCKICAENDKDVKIEPCGHLMCTSCLTSW" +
        "QESEGQGCPFCRCEIKGTEPIVVDPFDPRGSGSLLRQGAEGAPSPNYDDDDDERADDTLFMMKELAGA" +
        "KVERPPSPFSMAPQASLPPVPPRLDLLPQRVCVPSSASALGTASKAASGSLHKDKPLPVPPTLRDLPP" +
        "PPPPDRPYSVGAESRPQRRPLPCTPGDCPSRDKLPPVPSSRLGDSWLPRPIPKVPVSAPSSSDPWTGR" +
        "ELTNRHSLPFSLPSQMEPRPDVPRLGSTFSLDTSMSMNSSPLVGPECDHPKIKPSSSANAIYSLAARP" +
        "LPVPKLPPGEQCEGEEDTEYMTPSSRPLRPLDTSQSSRACDCDQQIDSCTYEAMYNIQSQAPSITESS" +
        "TFGEGNLAAAHANTGPEESENEDDGYDVPKPPVPAVLARRTLSDISNASSSFGWLSLDGDPTTNVTEG" +
        "SQVPERPPKPFPRRINSERKAGSCQQGSGPAASAATASPQLSSEIENLMSQGYSYQDIQKALVIAQNN" +
        "IEMAKNILREFVSISSPAHVAT", "pdb")
    best = select_best_pdb(blast_result['hits'], 904)
    ok_('hit_type' in best)
    eq_(best['id'], '2JUJ')


@with_setup(setup, teardown)
def test_select_best_swissprot_1crn():
    blast_result = mrs_blast.blast(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN", "sprot")
    best = select_best_swissprot(blast_result['hits'], 10)
    eq_(best['id'], 'CRAM_CRAAB')


@with_setup(setup, teardown)
def test_compare_pdb():
    seq = "MVLSEGEWQLVLHVWAKVEADVAGHGQDILIRLFKSHPETLEKFDRVKHLKTEAEMKASEDLK" + \
          "KHGVTVLTALGAILKKKGHHEAELKPLAQSHATKHKIPIKYLEFISEAIIHVLHSRHPGNFGA" + \
          "DAQGAMNKALELFRKDIAAKYKELGYQG"

    # 1MYM is from 1997-12-31
    # 1MTJ is from 1995-09-15
    # They have the same sequence and resolution
    best = _pick_best_pdb_hit({'id': '1MYM', 'hit_type': 'STRUCTURE',
                               'hsps': [{'midline': seq, 'bitScore': 0}]},
                              {'id': '1MTJ', 'hit_type': 'STRUCTURE',
                               'hsps': [{'midline': seq, 'bitScore': 0}]})

    # Should pick the latest entry
    eq_(best ['id'].upper(), '1MYM')


@with_setup(setup, teardown)
def test_has_allowed_method():
    # X-ray
    eq_(_has_allowed_method({'id': '1CRN'}), True)
    # Electron Microscopy
    eq_(_has_allowed_method({'id': '6AYF'}), True)
    # NMR
    eq_(_has_allowed_method({'id': '1J8K'}), False)
    # Nonexistent
    eq_(_has_allowed_method({'id': '0XXX'}), False)


@with_setup(setup, teardown)
@patch("hope.controllers.blacklist.blacklist_has_entry")
def test_skip_blacklisted(mock_blacklist_has_entry):
    blacklisted = '3nte'

    def fake_blacklist_has_entry(pdbid):
        return pdbid.upper() == blacklisted.upper()

    mock_blacklist_has_entry.side_effect = fake_blacklist_has_entry

    blast_result = mrs_blast.blast("PIVQNIQGQMVHQAISPRTLNAWVKVVEEKAFSPEVIP" +
"MFSALSEGATPQDLNTMLNTVGGHQAAMQMLKETINEEAAEWDRVHPVHAGPIAPGQMREPRGSDIAGTTSTL" +
"QEQIGWMTNNPPIPVGEIYKRWIILGLNKIVRMYSPTSILDIRQGPKEPFRDYVDRFYKTLRAEQASQEVKNW" +
"MTETLLVQNANPDCKTILKALGPAATLEEMMTAC", "pdbfinder")

    best = select_best_pdb(blast_result['hits'], 30)
    ok_(best['id'].upper() != blacklisted.upper())


@with_setup(setup, teardown)
def test_skip_unaligned():
    blast_result = mrs_blast.blast("MDNVLPVDSDLSPNISTNTSEPNQFVQPAWQIVLWAAA" +
"YTVIVVTSVVGNVVVMWIILAHKRMRTVTNYFLVNLAFAEASMAAFNTVVNFTYAVHNEWYYGLFYCKFHNFF" +
"PIAAVFASIYSMTAVAFDRYMAIIHPLQPRLSATATKVVICVIWVLALLLAFPQGYYSTTETMPSRVVCMIEW" +
"PEHPNKIYEKVYHICVTVLIYFLPLLVIGYAYTVVGITLWASEIPGDSSDRYHEQVSAKRKVVKMMIVVVCTF" +
"AICWLPFHIFFLLPYINPDLYLKKFIQQVYLAIMWLAMSSTMYNPIIYCCLNDRFRLGFKHAFRCCPFISAGD" +
"YEGLEMKSTRYLQTQGSVYKVSRLETTISTVVGAHEEEPEDGPKATPSSLDLTSNCSSRSDSKTMTESFSFSS" +
"NVLS", "pdbfinder")

    hit_5uiw = list(filter(lambda hit: hit['id'].lower() == '5uiw',
                           blast_result['hits']))[0]
    ok_(not _is_position_inside_alignment(353, hit_5uiw))
