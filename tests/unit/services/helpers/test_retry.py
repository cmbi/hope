import requests

from nose.tools import with_setup, raises, eq_
from mock import patch

from hope.services.types import ServiceError
from hope.services.helpers.retry import request_retrier


def setup():
    request_retrier.interval = 1.0
    request_retrier.retries = 2


def teardown():
    pass


@with_setup(setup, teardown)
@raises(ServiceError)
def test_fail():
    request_retrier.get("http://nonexistent/")


@with_setup(setup, teardown)
@patch('requests.get')
def test_success(mock_get):

    fake_response = requests.Response()
    fake_response._content = "OK".encode('ascii')
    fake_response.status_code = 200
    mock_get.return_value = fake_response

    r = request_retrier.get("http://localhost:88888/")

    eq_(r.text, "OK")
