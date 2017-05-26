from unittest.mock import call, Mock, patch, ANY

import requests
from nose.tools import eq_, raises, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError, TimeoutError
from hope.services.interpro import InterproService


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('requests.post')
@patch('requests.get')
@with_setup(setup, teardown)
def test_run(mock_requests_get, mock_requests_post):
    mock_r_run = Mock(spec=requests.Response)
    mock_r_run.status_code = 200
    mock_r_run.text = '12345'

    mock_r_status = Mock(spec=requests.Response)
    mock_r_status.status_code = 200
    mock_r_status.text = 'FINISHED'

    mock_r_result = Mock(spec=requests.Response)
    mock_r_result.status_code = 200
    mock_r_result.text = 'this is the result'

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://interpro.com/api/run': mock_r_run,
            'http://interpro.com/api/status/12345': mock_r_status,
            'http://interpro.com/api/result/12345/xml': mock_r_result,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    interpro_service = InterproService('http://interpro.com/api')
    result = interpro_service.run("AMELK")

    eq_(result, 'this is the result')
    mock_requests_post.assert_has_calls([
        call('http://interpro.com/api/run',
             data={'goterms': True,
                   'sequence': 'AMELK',
                   'email': 'hope@cmbi.ru.nl',
                   'pathways': False},
             timeout=ANY),
    ])
    mock_requests_get.assert_has_calls([
        call('http://interpro.com/api/status/12345', timeout=ANY),
        call('http://interpro.com/api/result/12345/xml', timeout=ANY),
    ])


@raises(ServiceError)
@patch('requests.post')
@patch('requests.get')
@with_setup(setup, teardown)
def test_create_service_error(mock_requests_get, mock_requests_post):
    mock_r_run = Mock(spec=requests.Response)
    mock_r_run.status_code = 200
    mock_r_run.text = '12345'

    mock_r_status = Mock(spec=requests.Response)
    mock_r_status.status_code = 200
    mock_r_status.text = 'FAILURE'

    mock_r_result = Mock(spec=requests.Response)
    mock_r_result.status_code = 200
    mock_r_result.text = '<error><description>this is an error</description></error>'

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://interpro.com/api/run': mock_r_run,
            'http://interpro.com/api/status/12345': mock_r_status,
            'http://interpro.com/api/result/12345/xml': mock_r_result,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    interpro_service = InterproService('http://interpro.com/api')
    interpro_service.run("AMELK")


@raises(TimeoutError)
@patch('requests.post')
@patch('requests.get')
@patch('hope.services.interpro.time')
@with_setup(setup, teardown)
def test_create_timeout_error(mock_time, mock_requests_get, mock_requests_post):
    mock_r_run = Mock(spec=requests.Response)
    mock_r_run.status_code = 200
    mock_r_run.text = '12345'

    mock_r_status = Mock(spec=requests.Response)
    mock_r_status.status_code = 200
    mock_r_status.text = 'RUNNING'

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://interpro.com/api/run': mock_r_run,
            'http://interpro.com/api/status/12345': mock_r_status,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    # There are many values here because the logging also accesses time.time.
    mock_time.side_effect = [0, 1000]

    interpro_service = InterproService('http://interpro.com/api')
    interpro_service.run("AMELK")


@raises(ValueError)
@patch('requests.post')
@patch('requests.get')
def test_create_value_error(mock_requests_get, mock_requests_post):
    mock_r_run = Mock(spec=requests.Response)
    mock_r_run.status_code = 200
    mock_r_run.text = '12345'

    mock_r_status = Mock(spec=requests.Response)
    mock_r_status.status_code = 200
    mock_r_status.text = 'NOT_FOUND'

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://interpro.com/api/run': mock_r_run,
            'http://interpro.com/api/status/12345': mock_r_status,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    interpro_service = InterproService('http://interpro.com/api')
    interpro_service.run("AMELK")
