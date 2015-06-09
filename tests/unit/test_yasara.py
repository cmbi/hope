import requests
import shutil
from mock import call, MagicMock, Mock, patch
from nose.tools import eq_, with_setup
from StringIO import StringIO
from zipfile import ZipFile

from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError
from hope.services.yasara import yasara_script


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.services.yasara.open', create=True)
@patch('requests.post')
@patch('os.path.exists')
@with_setup(setup, teardown)
def test_run(mock_exists, mock_requests_post, mock_open):
    mock_open.return_value = MagicMock(spec=file)
    m_file = mock_open.return_value.__enter__.return_value
    m_file.read.side_effect = ['script-content', 'Contents of errorexit.txt']

    zip_data = StringIO()
    with ZipFile(zip_data, mode='w') as zf:
        zf.writestr('errorexit.txt', 'Contents of errorexit.txt')
    yasara_script.url = 'http://fake-url'
    yasara_script.output_dir = 'test_output'

    mock_exists.side_effect = [True, False, False]

    mock_response = Mock(spec=requests.Response)
    mock_response.status_code = 200
    mock_response.iter_content.return_value = zip_data.getvalue()
    mock_requests_post.return_value = mock_response

    try:
        has_raised_error = False
        try:
            yasara_script.run('script-filename', 'subfolder')
        except ServiceError as e:
            eq_(str(e), 'Contents of errorexit.txt')
            has_raised_error = True
        assert has_raised_error

        mock_exists.assert_has_calls(
            [call('script-filename'), call('test_output')])
        mock_requests_post.assert_called_with('http://fake-url', stream=True,
                                              data={'script': 'script-content'})
    finally:
        shutil.rmtree('test_output')
