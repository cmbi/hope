from hope.services.helpers.cache import cache_manager as cm
from hope.services.whatif import whatif
from hope.default_settings import WHATIF_URL


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


def test_is_structure_unstable():
    whatif.url = WHATIF_URL
    print whatif.call('DownloadPDB', '1CRN')
