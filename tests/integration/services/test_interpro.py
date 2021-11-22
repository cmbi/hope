from nose.tools import ok_, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.interpro import InterproService


def setup():
    cm.disable()

def teardown():
    cm.enable()


@with_setup(setup, teardown)
def test_run():
    from hope.settings import INTERPRO_URL

    service = InterproService(INTERPRO_URL)
    result = service.run("TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN")

    ok_("protein-matches" in result)


@with_setup(setup, teardown)
def test_run():
    from hope.settings import INTERPRO_URL
    service = InterproService(INTERPRO_URL)

    result = service.run("MKALIVLGLVLLSVTVQGKVFERCELARTLKRLGMDGYRGISLANWMCLAKWESGYNTRATNYNAGDRSTDYGIFQINSRYWCNDGKTPGAVNACHLSCSALLQDNIADAVACAKRVVRDPQGIRAWVAWRNRCQNRDVRQYVQGCGV")

    ok_("protein-matches" in result)
