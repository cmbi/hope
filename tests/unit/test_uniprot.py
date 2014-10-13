import requests
from mock import Mock, patch

from hope.services.uniprot import get_dataset_entry


@patch('requests.get')
def test_get_dataset_entry(mock_requests):
    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.headers = {'content-type': 'application/xml'}
    mock_requests.return_value = mock

    get_dataset_entry("uniprot", "P12345")

    mock_requests.assert_called_once_with(
        "http://www.uniprot.org/uniprot/P12345.xml", stream=True)
