from nose.tools import eq_, with_setup

from hope.default_settings import WHATIF_URL
from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
from hope.services.helpers.cache import cache_manager as cm
from hope.services.whatif import whatif


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })
    whatif.url = WHATIF_URL


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_get_sequence():
    sequence = WhatifSequenceProvider.get_sequence('3KHO')
    eq_(sequence, 'IWQHPRFAAKKRSSMVKFHCYTNHSGALTWFRKRGSQQPQELVSGRIVQTQNGSVYT' +
                  'LTIQNIQYEDNGIYFCKQKDSCGTELLVLGFCSQIWQHPRFAAKKRSSMVKFHCYTN' +
                  'HSGALTWFRKRGSQQPQELVSEEGRIVQTQNGSVYTLTIQNIQYEDNGIYFCKQKCN' +
                  'VTDSCGTELLVL')
