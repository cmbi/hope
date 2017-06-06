from unittest.mock import patch
from nose.tools import raises, with_setup

from hope.services.types import RecoverableServiceError
from hope.services.whatif import whatif
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })

    whatif.url = "http://does.not.exist/wsdl"

def teardown():
    cm.reset()


@patch("hope.services.helpers.soap.run")
@raises(RecoverableServiceError)
@with_setup(setup, teardown)
def test_resubmit(mock_soap_run):
    mock_soap_run.side_effect = Exception(
        "WHAT IF is not ready, please resubmit"
    )

    whatif.call("UploadPDB", "EMPTY")
