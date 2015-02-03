from nose.tools import eq_, with_setup

from hope.default_settings import GO_URL
from hope.domain.go_terms.providers.ebi import GoTermProvider
from hope.services.ebi import go
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })
    go.url = GO_URL


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_get_interesting_parents():
    go_term_provider = GoTermProvider()
    terms = go_term_provider._get_interesting_parents('GO:0006355')
    eq_(terms, [])


@with_setup(setup, teardown)
def test_get_direct_parents():
    go_term_provider = GoTermProvider()
    terms = go_term_provider._get_direct_parents('GO:0006355')
    eq_(terms, ['GO:2000112', 'GO:0010468', 'GO:1903506', 'GO:0006351'])


@with_setup(setup, teardown)
def test_get_all_parents():
    go_term_provider = GoTermProvider()
    terms = go_term_provider._get_all_parents('GO:0006355')
    eq_(len(terms), 47)
    eq_(terms, ['GO:0019219', 'GO:0032774', 'GO:0019222', 'GO:0031326',
                'GO:0031323', 'GO:0090304', 'GO:0044249', 'GO:0034641',
                'GO:0006807', 'GO:0034645', 'GO:1901362', 'GO:0050789',
                'GO:0097659', 'GO:0080090', 'GO:0006139', 'GO:0044260',
                'GO:2000112', 'GO:0071704', 'GO:0010467', 'GO:0065007',
                'GO:1901360', 'GO:0010468', 'GO:0018130', 'GO:1901576',
                'GO:0060255', 'GO:0006725', 'GO:0009987', 'GO:0009889',
                'GO:1903506', 'GO:0050794', 'GO:0009058', 'GO:0009059',
                'GO:0008150', 'GO:0051171', 'GO:0008152', 'GO:2001141',
                'GO:0034654', 'GO:0046483', 'GO:0016070', 'GO:0044238',
                'GO:0044271', 'GO:0051252', 'GO:0044237', 'GO:0043170',
                'GO:0010556', 'GO:0006351', 'GO:0019438'])


@with_setup(setup, teardown)
def test_get_filtered_go_term():
    go_term_provider = GoTermProvider()
    terms = go_term_provider.get_filtered_go_term('GO:0070283')

    expected = {
        'id': 'GO:0070283',
        'interesting_parents': [{
            'id': 'GO:0003824',
            'interesting_parents': [{
                'id': 'GO:0003674',
                'interesting_parents': [],
                'name': 'molecular_function'}],
            'name': 'catalytic activity'}],
        'name': 'radical SAM enzyme activity'}

    eq_(terms, expected)
