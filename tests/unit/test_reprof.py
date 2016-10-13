import json
from unittest.mock import Mock, patch

import requests
from nose.tools import with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.reprof import ReprofService


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('requests.post')
@with_setup(setup, teardown)
def test_get_reprof(mock_requests):
    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.json.return_value = {'reprof': 'this is the return value'}
    mock_requests.return_value = mock

    service = ReprofService("http://reprof")
    service.get("AMELK", "test")

    mock_requests.assert_called_once_with(
        "http://reprof/reprof/", json={'sequence': 'AMELK', 'id': 'test'})
