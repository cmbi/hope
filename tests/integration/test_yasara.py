import os

from nose.tools import ok_, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.yasara import yasara


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_model_from_sequence():
    from hope.default_settings import YASARA_URL, YASARA_OUTPUT_DIR

    yasara.url = YASARA_URL
    yasara.output_dir = YASARA_OUTPUT_DIR
    extracted_files = yasara.model_from_sequence(
        "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN", 10, 95)
    ok_(len(extracted_files) > 0)
    map(lambda f: ok_(os.path.exists(f)), extracted_files)
    map(os.remove, extracted_files)
