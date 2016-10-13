import json
from unittest.mock import call, Mock, patch, ANY

import requests
import requests_mock
from nose.tools import eq_, raises, with_setup

from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError, TimeoutError
from hope.services.kmad import KmadService


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('requests.post')
@patch('requests.get')
@with_setup(setup, teardown)
def test_create(mock_requests_get, mock_requests_post):
    mock_r_create = Mock(spec=requests.Response)
    mock_r_create.status_code = 200
    mock_r_create.text = json.dumps({'id': '12345'})

    mock_r_status = Mock(spec=requests.Response)
    mock_r_status.status_code = 200
    mock_r_status.text = json.dumps({'status': 'SUCCESS'})

    mock_r_result = Mock(spec=requests.Response)
    mock_r_result.status_code = 200
    mock_r_result.text = json.dumps({'result': 'this is the result'})

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://kmad.com/api/create/predict/': mock_r_create,
            'http://kmad.com/api/status/predict/12345': mock_r_status,
            'http://kmad.com/api/result/predict/12345': mock_r_result,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    kmad_service = KmadService('http://kmad.com/api')
    data = {'seq_data': 'TESTSEQ', 'prediction_methods': 'disopred'}
    result = kmad_service.create("predict", data)

    eq_(result, 'this is the result')
    mock_requests_post.assert_has_calls([
        call('http://kmad.com/api/create/predict/',
             data=data, timeout=ANY),
    ])
    mock_requests_get.assert_has_calls([
        call('http://kmad.com/api/status/predict/12345',
             timeout=ANY),
        call('http://kmad.com/api/result/predict/12345',
             stream=True, timeout=ANY),
    ])


@raises(ServiceError)
@patch('requests.post')
@patch('requests.get')
@with_setup(setup, teardown)
def test_create_service_error(mock_requests_get, mock_requests_post):
    mock_r_create = Mock(spec=requests.Response)
    mock_r_create.status_code = 200
    mock_r_create.text = json.dumps({'id': '12345'})

    mock_r_status = Mock(spec=requests.Response)
    mock_r_status.status_code = 200
    mock_r_status.text = json.dumps({'status': 'FAILURE'})

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://kmad.com/api/create/predict/': mock_r_create,
            'http://kmad.com/api/status/predict/12345': mock_r_status,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    kmad_service = KmadService('http://kmad.com/api')
    data = {'seq_data': 'TESTSEQ', 'prediction_methods': 'disopred'}
    kmad_service.create("predict", data)


@raises(ServiceError)
@with_setup(setup, teardown)
def test_not_configured():
    kmad_service = KmadService(url=None)
    data = {}
    kmad_service.create("predict", data)


def test_url():
    kmad_service = KmadService(url=None)
    url = 'http://www.kmad.com'
    kmad_service.url = url
    eq_(kmad_service._url, url)


@raises(TimeoutError)
@with_setup(setup, teardown)
@requests_mock.Mocker()
def test_timeout_error(mock_requests):
    data = {}
    url = "http://kmad.com"
    mock_requests.register_uri('POST', 'http://kmad.com/create/predict/',
                               text=json.dumps({'id': '12345'}))
    mock_requests.register_uri('GET', 'http://kmad.com/status/predict/12345',
                               text=json.dumps({'status': 'PENDING'}))
    kmad = KmadService(url=url)
    kmad.create('predict', data, 1, 90, 1)
