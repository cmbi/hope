import requests
import os
from StringIO import StringIO
from zipfile import ZipFile

from mock import Mock, patch
from nose.tools import eq_, raises, with_setup

from hope.services.yasara import YasaraService, YasaraError


def remove_created_files():
    files = ['errorexit.txt', 'yasara.err']
    for file_ in files:
        if os.path.exists(file_):
            os.remove(file_)


@patch('requests.post')
def test_model_from_pdb(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.writestr('example.txt', 'This is the content.')
    zip_file.writestr('another.txt', 'Another file.')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://yasara.cgi': mock,
        }
        return r_map.get(k)
    mock_requests.side_effect = get_response_mock

    yasara_service = YasaraService("http://yasara.cgi", "/tmp/")
    result = yasara_service.model_from_pdb("dummy", 10, 95)
    eq_(result, ['/tmp/275876e34cf609db118f3d84b799a790/example.txt',
                 '/tmp/275876e34cf609db118f3d84b799a790/another.txt'])

    for file_ in result:
        os.remove(file_)


@patch('requests.post')
def test_model_from_sequence(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.writestr('example.txt', 'This is the content.')
    zip_file.writestr('another.txt', 'Another file.')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://yasara.cgi': mock,
        }
        return r_map.get(k)
    mock_requests.side_effect = get_response_mock

    yasara_service = YasaraService("http://yasara.cgi", "/tmp/")
    result = yasara_service.model_from_sequence("dummy", 10, 95)
    eq_(result, ['/tmp/275876e34cf609db118f3d84b799a790/example.txt',
                 '/tmp/275876e34cf609db118f3d84b799a790/another.txt'])

    for file_ in result:
        os.remove(file_)


@raises(YasaraError)
@patch('requests.post')
def test_model_from_sequence_empty_zip_file(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://yasara.cgi': mock,
        }
        return r_map.get(k)
    mock_requests.side_effect = get_response_mock

    yasara_service = YasaraService("http://yasara.cgi", "/tmp/")
    yasara_service.model_from_sequence("dummy", 10, 95)


@raises(YasaraError)
@patch('requests.post')
@with_setup(None, remove_created_files)
def test_model_from_sequence_yasara_err(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.writestr('yasara.err', 'An error occurred in yasara.')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://yasara.cgi': mock,
        }
        return r_map.get(k)
    mock_requests.side_effect = get_response_mock

    yasara_service = YasaraService("http://yasara.cgi", "/tmp/")
    yasara_service.model_from_sequence("dummy", 10, 95)


@raises(YasaraError)
@patch('requests.post')
@with_setup(None, remove_created_files)
def test_model_from_sequence_errorexit(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.writestr('errorexit.txt', 'An error occurred in yasara.')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://yasara.cgi': mock,
        }
        return r_map.get(k)
    mock_requests.side_effect = get_response_mock

    yasara_service = YasaraService("http://yasara.cgi", "/tmp/")
    yasara_service.model_from_sequence("dummy", 10, 95)
