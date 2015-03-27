from nose.tools import eq_, ok_, with_setup

from hope.domain.method import select_best_pdb, select_best_swissprot
from hope.default_settings import MRS_BLAST_URL, MRS_SEARCH_URL
from hope.services.helpers.cache import cache_manager as cm
from hope.services.mrs import mrs_blast, mrs_search


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })
    mrs_blast.url = MRS_BLAST_URL
    mrs_search.url = MRS_SEARCH_URL


def teardown():
    cm.reset()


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
