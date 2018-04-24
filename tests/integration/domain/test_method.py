from nose.tools import eq_, ok_, with_setup
from mock import patch

from hope.domain.method import (select_best_pdb, select_best_swissprot,
                                _is_position_inside_alignment,
                                _pick_best_pdb_hit, _has_allowed_method,
                                _has_sufficient_length,
                                calc_percentage_identity)
from hope.settings import (MRS_BLAST_URL, MRS_SEARCH_URL, MONGODB_URI,
                           UNIPROT_URL)
from hope.services.helpers.cache import cache_manager as cm
from hope.services.mrs import mrs_blast, mrs_search
from hope.storage import storage
from hope.services.uniprot import uniprot


def setup():
    cm.disable()
    mrs_blast.url = MRS_BLAST_URL
    mrs_search.url = MRS_SEARCH_URL
    uniprot.url = UNIPROT_URL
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
    ok_(best is not None)

@with_setup(setup, teardown)
def test_select_best_pdb_1crn():
    blast_result = mrs_blast.blast(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN", "pdb")
    best = select_best_pdb(blast_result['hits'], 10)
    ok_(best is not None)


@with_setup(setup, teardown)
def test_select_no_structure():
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

    # 5j3x should not cover residue 904

    hits_5j3x = filter(lambda hit: hit['id'].lower() == '5j3x',
                       blast_result['hits'])

    best = select_best_pdb(hits_5j3x, 904)
    eq_(best, None)


@with_setup(setup, teardown)
def test_select_best_swissprot_1crn():
    # Swissprot should have CRAM_CRAAB, with high identity
    blast_result = mrs_blast.blast(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN", "sprot")
    best = select_best_swissprot(blast_result['hits'], 10)
    ok_(calc_percentage_identity(best) > 95.0)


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


def test_skip_unaligned():
    blast_result = mrs_blast.blast("MDNVLPVDSDLSPNISTNTSEPNQFVQPAWQIVLWAAA" +
"YTVIVVTSVVGNVVVMWIILAHKRMRTVTNYFLVNLAFAEASMAAFNTVVNFTYAVHNEWYYGLFYCKFHNFF" +
"PIAAVFASIYSMTAVAFDRYMAIIHPLQPRLSATATKVVICVIWVLALLLAFPQGYYSTTETMPSRVVCMIEW" +
"PEHPNKIYEKVYHICVTVLIYFLPLLVIGYAYTVVGITLWASEIPGDSSDRYHEQVSAKRKVVKMMIVVVCTF" +
"AICWLPFHIFFLLPYINPDLYLKKFIQQVYLAIMWLAMSSTMYNPIIYCCLNDRFRLGFKHAFRCCPFISAGD" +
"YEGLEMKSTRYLQTQGSVYKVSRLETTISTVVGAHEEEPEDGPKATPSSLDLTSNCSSRSDSKTMTESFSFSS" +
"NVLS", "pdbfinder")

    hits_2ks9 = filter(lambda hit: hit['id'].lower() == '2ks9',
                        blast_result['hits'])

    ok_(len(hits_2ks9) > 0)
    best = select_best_pdb(hits_2ks9, 370)
    eq_(best, None)


@patch('hope.domain.method.blacklist_has_entry')
def test_skip_blacklisted(mock_blacklist_has_entry):

    def is_2ks9(pdbid):
        return pdbid.lower() == '2ks9'
    mock_blacklist_has_entry.side_effect = is_2ks9

    blast_result = mrs_blast.blast("MDNVLPVDSDLSPNISTNTSEPNQFVQPAWQIVLWAAA" +
"YTVIVVTSVVGNVVVMWIILAHKRMRTVTNYFLVNLAFAEASMAAFNTVVNFTYAVHNEWYYGLFYCKFHNFF" +
"PIAAVFASIYSMTAVAFDRYMAIIHPLQPRLSATATKVVICVIWVLALLLAFPQGYYSTTETMPSRVVCMIEW" +
"PEHPNKIYEKVYHICVTVLIYFLPLLVIGYAYTVVGITLWASEIPGDSSDRYHEQVSAKRKVVKMMIVVVCTF" +
"AICWLPFHIFFLLPYINPDLYLKKFIQQVYLAIMWLAMSSTMYNPIIYCCLNDRFRLGFKHAFRCCPFISAGD" +
"YEGLEMKSTRYLQTQGSVYKVSRLETTISTVVGAHEEEPEDGPKATPSSLDLTSNCSSRSDSKTMTESFSFSS" +
"NVLS", "pdbfinder")

    filtered_hits = filter(lambda hit: hit['id'].lower() in ['2ks9', '4rwd'],
                           blast_result['hits'])

    ok_(len(filtered_hits) > 0)
    best = select_best_pdb(filtered_hits, 100)
    ok_(best['id'].lower() !='2ks9')
