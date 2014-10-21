import requests
import os
from StringIO import StringIO
from zipfile import ZipFile

from mock import Mock, patch
from nose.tools import eq_, raises, with_setup

from hope.services.yasara import run_macro_pdb, run_macro_sequence, YasaraError


def remove_created_files():
    files = ['errorexit.txt', 'yasara.err']
    for file_ in files:
        if os.path.exists(file_):
            os.remove(file_)


@patch('requests.post')
def test_run_macro_pdb(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.writestr('example.txt', 'This is the content.')
    zip_file.writestr('another.txt', 'Another file.')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    mock_requests.side_effect = lambda k, params, stream: \
        {'http://wiws.cmbi.ru.nl:8081/cgi-bin/yasara.cgi': mock}.get(k)

    result = run_macro_pdb("dummy", "AAA")
    eq_(result, ['/tmp/e1faffb3e614e6c2fba74296962386b7/example.txt',
                 '/tmp/e1faffb3e614e6c2fba74296962386b7/another.txt'])

    for file_ in result:
        os.remove(file_)


@patch('requests.post')
def test_run_macro_sequence(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.writestr('example.txt', 'This is the content.')
    zip_file.writestr('another.txt', 'Another file.')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    mock_requests.side_effect = lambda k, params, stream: \
        {'http://wiws.cmbi.ru.nl:8081/cgi-bin/yasara.cgi': mock}.get(k)

    result = run_macro_sequence("dummy", "AAA")
    eq_(result, ['/tmp/e1faffb3e614e6c2fba74296962386b7/example.txt',
                 '/tmp/e1faffb3e614e6c2fba74296962386b7/another.txt'])

    for file_ in result:
        os.remove(file_)


@raises(YasaraError)
@patch('requests.post')
def test_run_macro_empty_zip_file(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    mock_requests.side_effect = lambda k, params, stream: \
        {'http://wiws.cmbi.ru.nl:8081/cgi-bin/yasara.cgi': mock}.get(k)

    run_macro_sequence("dummy", "AAA")


@raises(YasaraError)
@patch('requests.post')
@with_setup(None, remove_created_files)
def test_run_macro_yasara_err(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.writestr('yasara.err', 'An error occurred in yasara.')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    mock_requests.side_effect = lambda k, params, stream: \
        {'http://wiws.cmbi.ru.nl:8081/cgi-bin/yasara.cgi': mock}.get(k)

    run_macro_sequence("dummy", "AAA")


@raises(YasaraError)
@patch('requests.post')
@with_setup(None, remove_created_files)
def test_run_macro_errorexit(mock_requests):
    zip_data = StringIO()
    zip_file = ZipFile(zip_data, 'w')
    zip_file.writestr('errorexit.txt', 'An error occurred in yasara.')
    zip_file.close()

    mock = Mock(spec=requests.Response)
    mock.status_code = 200
    mock.content = zip_data.getvalue()
    mock.iter_content.return_value = mock.content

    mock_requests.side_effect = lambda k, params, stream: \
        {'http://wiws.cmbi.ru.nl:8081/cgi-bin/yasara.cgi': mock}.get(k)

    run_macro_sequence("dummy", "AAA")
