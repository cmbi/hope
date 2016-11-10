from nose.tools import ok_
from nose.plugins.attrib import attr

from hope.default_settings import WHATIF_URL, YASARA_URL, YASARA_OUTPUT_DIR
from hope.domain.stability_checker import is_structure_unstable
from hope.services.helpers.cache import cache_manager as cm
from hope.services.whatif import whatif
from hope.services.yasara import yasara_script


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@attr('disabled')
def test_stability_checker():
    whatif.url = WHATIF_URL
    yasara_script.output_dir = YASARA_OUTPUT_DIR
    yasara_script.url = YASARA_URL
    unstable = is_structure_unstable('4KBL')
    ok_(not unstable)
    unstable = is_structure_unstable('1CRN')
    ok_(not unstable)
    unstable = is_structure_unstable('2MZ7')
    ok_(unstable)
