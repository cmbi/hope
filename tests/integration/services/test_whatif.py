from nose.tools import with_setup, ok_

from hope.settings import WHATIF_URL
from hope.services.helpers.cache import cache_manager as cm
from hope.services.whatif import whatif, pdb_downloader


whatif.url = WHATIF_URL
pdb_downloader.url = WHATIF_URL


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_whatif_show_hydrogen_bonds_2J7T():
    whatif.call('ShowHydrogenBondsM', '2J7T')


@with_setup(setup, teardown)
def test_whatif_show_access_and_symmetry():
    whatif.call('ShowAccessAndSymmetry', '1AUK')


@with_setup(setup, teardown)
def test_pdb_download_large_file():
    content = pdb_downloader.download('2Y69')
    ok_(content.startswith('HEADER'))
    ok_(content.endswith('END'))
