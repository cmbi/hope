from unittest.mock import patch

from nose.tools import eq_, with_setup

from hope.default_settings import HOMMOD_URL, HOMMOD_OUTPUT_DIR
from hope.domain import modeler
from hope.services.helpers.cache import cache_manager as cm
from hope.services.hommod import modeling_service


def setup():
    modeling_service.url = HOMMOD_URL
    modeling_service.output_dir = HOMMOD_OUTPUT_DIR

    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.domain.modeler.whatif')
@with_setup(setup, teardown)
def test_from_sequence(mock_whatif):
    mock_whatif.call.return_value = '1234AB'
    sequence = "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN"
    result = modeler.from_sequence(sequence, 10, None)
    eq_(result['ac_code'], '1234AB')
