from nose.tools import eq_, with_setup

from hope.domain.go_terms.providers.ebi import GoTermProvider
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.disable()


def teardown():
    cm.enable()


@with_setup(setup, teardown)
def test_load_interesting_parents():
    go_term_provider = GoTermProvider()
    terms = go_term_provider._load_interesting_parents()

    eq_(len(terms), 70)
