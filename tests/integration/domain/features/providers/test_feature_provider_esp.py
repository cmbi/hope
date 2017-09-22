import os
import shutil
import tempfile

from nose.tools import ok_, eq_, with_setup

from hope.services.mrs import mrs_search
from hope.services.esp import esp
from hope.services.helpers.cache import cache_manager as cm
from hope.domain.features.providers.esp import EspFeatureProvider

from hope.settings import ESP_OUTPUT_DIR, ESP_URL, MRS_SEARCH_URL

TMP_OUTPUT_DIR = tempfile.mkdtemp()

def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })

    if not os.path.isdir(TMP_OUTPUT_DIR):
        os.mkdir(TMP_OUTPUT_DIR)

    esp.output_dir = TMP_OUTPUT_DIR
    esp.url = ESP_URL
    mrs_search.url = MRS_SEARCH_URL


def teardown():
    cm.reset()
    shutil.rmtree(TMP_OUTPUT_DIR)


@with_setup(setup, teardown)
def test_get_features():
    features = EspFeatureProvider.get_features('P01892')

    ok_(len(features) > 0)
    eq_(features[0]['type_'], 'ESP_VARIANT')
