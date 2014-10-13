import json

import requests
from mock import Mock, patch

from hope.services.reprof import get_reprof


@patch('requests.post')
def test_get_reprof(mock_requests):
    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.text = json.dumps({'reprof': 'this is the return value'})
    mock_requests.return_value = mock

    get_reprof("AMELK", "test")

    mock_requests.assert_called_once_with(
        "http://cmbi23.cmbi.umcn.nl:8014/api/reprof",
        data={'sequence': 'AMELK', 'id': 'test'})
