from nose.tools import ok_, eq_, with_setup

from hope.settings import WHATIF_URL
from hope.domain.features.providers.whatif import WhatifFeatureProvider
from hope.services.helpers.cache import cache_manager as cm
from hope.services.whatif import whatif


whatif.url = WHATIF_URL


def setup():
    cm.disable()


def teardown():
    cm.enable()


@with_setup(setup, teardown)
def test_get_solvent_accessibility():
    features = WhatifFeatureProvider._get_solvent_accessibility('1crn')
    eq_(len(features), 46)
    eq_(features[0]['source'], 'whatif')
    eq_(features[0]['position'], 1)


@with_setup(setup, teardown)
def test_get_cysteine_bridges():
    features = WhatifFeatureProvider._get_cysteine_bridges('1ejg')
    eq_(len(features), 3)


@with_setup(setup, teardown)
def test_all_features():
    features = WhatifFeatureProvider.get_features('1crn')
    ok_(len(features) > 0)
