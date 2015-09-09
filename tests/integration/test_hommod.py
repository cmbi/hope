import os

from nose.tools import eq_, ok_

from hope.services.hommod import ModelingService


def test_run():
    from hope.default_settings import HOMMOD_URL

    modeling_service = ModelingService(HOMMOD_URL, '/tmp')
    result = modeling_service.run(
            "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN", 10, 'HUMAN')

    eq_(os.path.split(result)[0], '/tmp')
    ok_(os.path.exists(result))
