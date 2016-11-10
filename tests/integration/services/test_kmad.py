from nose.tools import ok_, with_setup
from nose.plugins.attrib import attr

from hope.services.helpers.cache import cache_manager as cm
from hope.services.kmad import KmadService


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@attr('disabled')
@with_setup(setup, teardown)
def test_kmad_disordered():
    '''
    test KMAD on a disordered protein
    '''
    from hope.default_settings import KMAD_URL

    kmad_service = KmadService(KMAD_URL)
    sequence = ">seq\nMKTALILLSILGMACAFSMKNLHRRVKIEDSEENGVFKYRPRYYLYKHAYFYPHLKRFPVQ" \
               "GSSDSSEENGDDSSEEEEEEEETSNEGENNEESNEDEDSEAENTTLSATTLGYGEDATPGT" \
               "GYTGLAAIQLPKKAGDITNKATKEKESDEEEEEEEEGNENEESEAEVDENEQGINGTS"
    data = {'seq_data': sequence, 'position': '67', 'mutant_aa': 'A'}
    kmad_result = kmad_service.create('ptms', data)
    ok_(kmad_result)
    ok_('residues' in kmad_result)
    ok_('position' in kmad_result['residues'][0])
    ok_('ptms' in kmad_result['residues'][0])

    kmad_result = kmad_service.create('motifs', data)
    ok_(kmad_result)
    ok_('position' in kmad_result)
    ok_('motifs' in kmad_result)

    data = {'seq_data': sequence, 'prediction_methods': 'iupred disopred'}
    kmad_result = kmad_service.create('predict', data)
    ok_(kmad_result)
    ok_('prediction' in kmad_result)
    ok_('prediction_text' in kmad_result)

    # check if most of the residues are disordered in the consensus
    consensus = kmad_result['prediction']['consensus']
    strct_number = consensus.count(0)
    ok_(strct_number < (len(consensus) / 2))


@with_setup(setup, teardown)
def test_kmad_structured():
    '''
    test KMAD on a structured protein
    '''
    from hope.default_settings import KMAD_URL

    kmad_service = KmadService(KMAD_URL)
    sequence = "TTCCPSIVARSNFNVCRLPGTPEALCATYTGCIIIPGATCPGDYAN"
    data = {'seq_data': sequence, 'prediction_methods': 'iupred disopred'}
    kmad_result = kmad_service.create('predict', data)
    ok_(kmad_result)
    kmad_prediction = kmad_result['prediction']
    # all elements in the consensus prediction should be zeroes
    ok_(not any(kmad_prediction['consensus']))
