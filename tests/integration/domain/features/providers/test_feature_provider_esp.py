import os
import shutil
import tempfile

from nose.tools import ok_, eq_, with_setup

from hope.services.mrs import mrs_search
from hope.services.esp import esp
from hope.services.helpers.cache import cache_manager as cm
from hope.domain.features.providers.esp import _EspWorkerThread, EspFeatureProvider

from hope.settings import ESP_OUTPUT_DIR, ESP_URL, MRS_SEARCH_WSDL_URL, MRS_SEARCH_ENDPOINT_URL

TMP_OUTPUT_DIR = tempfile.mkdtemp()

def setup_tmp():
    cm.disable()

    if not os.path.isdir(TMP_OUTPUT_DIR):
        os.mkdir(TMP_OUTPUT_DIR)

    esp.output_dir = TMP_OUTPUT_DIR
    esp.url = ESP_URL
    mrs_search.wsdl_url = MRS_SEARCH_WSDL_URL
    mrs_search.endpoint_url = MRS_SEARCH_ENDPOINT_URL


def teardown_tmp():
    cm.enable()

    if os.path.isdir(TMP_OUTPUT_DIR):
        shutil.rmtree(TMP_OUTPUT_DIR)


@with_setup(setup_tmp, teardown_tmp)
def test_process_esp_file():
    esp_filenames = esp.download()

    # Nosetests hangs with threading, so don't!
    thread = _EspWorkerThread(esp_filenames[0])
    thread.run()

    ok_(len(thread.output.strip()) > 0)


def setup():
    esp.output_dir = ESP_OUTPUT_DIR
    esp.url = ESP_URL


def teardown():
    pass


@with_setup(setup, teardown)
def test_provide_features():
    features = EspFeatureProvider.get_features('Q5U3F8')
