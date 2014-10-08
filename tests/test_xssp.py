import json

import requests
from mock import call, Mock, patch, ANY
from nose.tools import eq_, raises

from hope.services.types import ServiceError, TimeoutError
from hope.services.xssp import XsspService


@patch('requests.post')
@patch('requests.get')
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
            'http://xssp.com/api/create/pdb_id/hssp_hssp': mock_r_create,
            'http://xssp.com/api/status/pdb_id/hssp_hssp/12345': mock_r_status,
            'http://xssp.com/api/result/pdb_id/hssp_hssp/12345': mock_r_result,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    xssp_service = XsspService('http://xssp.com/api')
    result = xssp_service.create("pdb_id", "hssp_hssp", "1crn")

    eq_(result, 'this is the result')
    mock_requests_post.assert_has_calls([
        call('http://xssp.com/api/create/pdb_id/hssp_hssp',
             data={'data': '1crn'}, timeout=ANY),
    ])
    mock_requests_get.assert_has_calls([
        call('http://xssp.com/api/status/pdb_id/hssp_hssp/12345',
             timeout=ANY),
        call('http://xssp.com/api/result/pdb_id/hssp_hssp/12345',
             stream=True, timeout=ANY),
    ])


@raises(ServiceError)
@patch('requests.post')
@patch('requests.get')
def test_create_service_error(mock_requests_get, mock_requests_post):
    mock_r_create = Mock(spec=requests.Response)
    mock_r_create.status_code = 200
    mock_r_create.text = json.dumps({'id': '12345'})

    mock_r_status = Mock(spec=requests.Response)
    mock_r_status.status_code = 200
    mock_r_status.text = json.dumps({'status': 'FAILURE'})

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://xssp.com/api/create/pdb_id/hssp_hssp': mock_r_create,
            'http://xssp.com/api/status/pdb_id/hssp_hssp/12345': mock_r_status,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    xssp_service = XsspService('http://xssp.com/api')
    xssp_service.create("pdb_id", "hssp_hssp", "1crn")


@raises(TimeoutError)
@patch('requests.post')
@patch('requests.get')
@patch('time.time')
def test_create_timeout_error(mock_time, mock_requests_get, mock_requests_post):
    mock_r_create = Mock(spec=requests.Response)
    mock_r_create.status_code = 200
    mock_r_create.text = json.dumps({'id': '12345'})

    mock_r_status = Mock(spec=requests.Response)
    mock_r_status.status_code = 200
    mock_r_status.text = json.dumps({'status': 'PENDING'})

    def get_response_mock(k, *args, **kwargs):
        r_map = {
            'http://xssp.com/api/create/pdb_id/hssp_hssp': mock_r_create,
            'http://xssp.com/api/status/pdb_id/hssp_hssp/12345': mock_r_status,
        }
        return r_map.get(k)

    mock_requests_get.side_effect = get_response_mock
    mock_requests_post.side_effect = get_response_mock

    # There are many values here because the logging also accesses time.time.
    mock_time.side_effect = [0, 0, 0, 0, 0, 1000]

    xssp_service = XsspService('http://xssp.com/api')
    xssp_service.create("pdb_id", "hssp_hssp", "1crn")
