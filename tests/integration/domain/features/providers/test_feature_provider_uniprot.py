import tempfile
import os
import shutil
import logging

from nose.tools import with_setup, ok_

from hope.domain.features.providers.uniprot import UniprotFeatureProvider
from hope.services.helpers.cache import cache_manager as cache
from hope.services.mrs import mrs_search
from hope.services.uniprot import humsavar
from hope import settings


_log = logging.getLogger(__name__)


def setup():
    cache.disable()
    mrs_search.wsdl_url = settings.MRS_SEARCH_WSDL_URL
    mrs_search.endpoint_url = settings.MRS_SEARCH_ENDPOINT_URL
    humsavar.url = settings.HUMSAVAR_URL
    humsavar.output_dir = tempfile.mkdtemp()

def teardown():
    if os.path.isdir(humsavar.output_dir):
        shutil.rmtree(humsavar.output_dir)


@with_setup(setup, teardown)
def test_opsin():
    features = UniprotFeatureProvider.get_features("opsd_human")
    ok_(len(features) > 10)


@with_setup(setup, teardown)
def test_crambin():
    features = UniprotFeatureProvider.get_features("cram_craab")
    ok_(len(features) > 10)

@with_setup(setup, teardown)
def test_a4():
    features = UniprotFeatureProvider.get_features("P05067")

    found = False

    for feature in features:
        _log.debug(f"feature {feature}")
        if feature['type_'] == "MUTAGEN" and "position" in feature and feature['position'] == 717 and feature['variation'] == "C,S":
            found = True

    assert found
