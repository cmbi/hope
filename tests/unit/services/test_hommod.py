from unittest.mock import patch, Mock

import requests
from nose.tools import eq_

from hope.settings import HOMMOD_HTTP_TIMEOUT
from hope.services.hommod import modeling_service


@patch('hope.services.hommod.os.path.join')
@patch('requests.get')
@patch('hope.services.hommod.open', create=True)
def test_download_file_404(mock_open, mock_get, mock_join):
    mock = Mock(spec=requests.Response)
    mock.status_code = 404
    mock_get.return_value = mock

    mock_join.return_value = 'filename'
    eq_(None, modeling_service._download_file('test_url', HOMMOD_HTTP_TIMEOUT))
