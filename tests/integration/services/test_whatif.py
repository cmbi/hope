from nose.tools import with_setup, eq_, ok_

from hope.settings import WHATIF_URL
from hope.services.helpers.cache import cache_manager as cm
from hope.services.whatif import whatif, pdb_downloader


whatif.url = WHATIF_URL
pdb_downloader.url = WHATIF_URL


def setup():
    cm.disable()


def teardown():
    cm.enable()


@with_setup(setup, teardown)
def test_whatif_show_hydrogen_bonds_2J7T():
    whatif.call('get_hydrogen_bonds_m', '2J7T')


@with_setup(setup, teardown)
def test_whatif_show_access_and_symmetry():
    whatif.call('get_access_and_symmetry', '1AUK')


@with_setup(setup, teardown)
def test_pdb_download_large_file():
    content = pdb_downloader.download('2Y69')
    lines = content.strip().split('\n')

    eq_(lines[0][:6], 'HEADER')
    eq_(lines[-1][:3], 'END')

    id_ = whatif.upload_pdb(content)
    ok_(len(id_) > 0)

    content = pdb_downloader.download(id_)
    ok_(len(content) > 0)
