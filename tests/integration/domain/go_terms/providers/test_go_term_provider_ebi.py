from nose.tools import ok_, eq_, with_setup

from hope.default_settings import GO_URL
from hope.domain.go_terms.providers.ebi import GoTermProvider
from hope.services.helpers.cache import cache_manager as cm
from hope.services.ebi import go

def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })
    go.url = GO_URL


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_get_filtered_go_term_0035014():
    # parent of 0035014 is 0019207, which is in the list of interesting parents.
    go_provider = GoTermProvider()
    term = go_provider.get_filtered_go_term("GO:0035014")
    eq_(term['id'], "GO:0035014")
    ok_('name' in term)

@with_setup(setup, teardown)
def test_get_filtered_go_term_0005525():
    # the entries of 0005525 don't have a name field.
    go_provider = GoTermProvider()
    term = go_provider.get_filtered_go_term("GO:0005525")
    eq_(term['id'], "GO:0005525")
    ok_('name' in term)
