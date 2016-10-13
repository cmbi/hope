from unittest.mock import Mock, patch

import requests

from hope.services.uniprot import uniprot


@patch('requests.get')
def test_get_dataset_entry(mock_requests):
    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.headers = {'content-type': 'application/xml'}
    mock_requests.return_value = mock

    uniprot.url = 'http://uniprot_url'
    uniprot.get_dataset_entry("uniprot", "P12345")

    mock_requests.assert_called_once_with(
        "http://uniprot_url/uniprot/P12345.xml", stream=True)
