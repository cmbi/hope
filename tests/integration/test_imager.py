import os

from nose.tools import eq_, ok_, with_setup

from hope.default_settings import WHATIF_URL, YASARA_URL, YASARA_OUTPUT_DIR
from hope.domain import imager
from hope.services.helpers.cache import cache_manager as cm
from hope.services.yasara import yasara_script
from hope.services.whatif import whatif


def setup():
    whatif.url = WHATIF_URL
    yasara_script.url = YASARA_URL
    yasara_script.output_dir = YASARA_OUTPUT_DIR

    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_create_stills():
    pdb_content = whatif.call('DownloadPDB', '1crn')
    image_files = imager.create_stills(pdb_content, 30, 'Pro')
    eq_(len(image_files), 5)
    print image_files
    map(lambda f: ok_(os.path.exists(f)), image_files)
    map(os.remove, [f for f in image_files])


@with_setup(setup, teardown)
def test_create_movies():
    pdb_content = whatif.call('DownloadPDB', '1crn')
    movie_files = imager.create_movies(pdb_content, 30, 'Pro')
    print movie_files
    eq_(len(movie_files), 2)
    map(lambda f: ok_(os.path.exists(f)), movie_files)
    map(os.remove, [f for f in movie_files])
