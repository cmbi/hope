from nose.tools import with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.whatif import whatif


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_whatif_show_hydrogen_bonds_2J7T():
    """
    Tests that calling ShowHydrogenBondsM with the accession code 2J7T doesn't
    raise an exception.

    See https://github.com/cmbi/hope-flask/issues/121.
    """
    from hope.default_settings import WHATIF_URL
    whatif.url = WHATIF_URL
    whatif.call('ShowHydrogenBondsM', '2J7T')
