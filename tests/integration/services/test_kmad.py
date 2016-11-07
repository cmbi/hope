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
def test_kmad():
    from hope.default_settings import KMAD_URL

    kmad_service = KmadService(KMAD_URL)
    sequence = "MKTALILLSILGMACAFSMKNLHRRVKIEDSEENGVFKYRPRYYLYKHAYFYPHLKRFPVQ" \
               "GSSDSSEENGDDSSEEEEEEEETSNEGENNEESNEDEDSEAENTTLSATTLGYGEDATPGT" \
               "GYTGLAAIQLPKKAGDITNKATKEKESDEEEEEEEEGNENEESEAEVDENEQGINGTS"
    data = {'seq_data': sequence, 'position': '67', 'mutant_aa': 'A'}
    kmad_result = kmad_service.create('ptms', data)
    ok_(len(kmad_result) > 0)

    kmad_result = kmad_service.create('motifs', data)
    ok_(len(kmad_result) > 0)

    data = {'seq_data': sequence, 'prediction_methods': 'globplot'}
    kmad_result = kmad_service.create('predict', data)
    ok_(len(kmad_result) > 0)
