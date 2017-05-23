import json
import logging
import time

import requests

from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError, TimeoutError

from hope.settings import (KMAD_JOB_TIMEOUT, KMAD_HTTP_TIMEOUT,
                           KMAD_POLL_INTERVAL)

__all__ = ['kmad']


_log = logging.getLogger(__name__)


class KmadService(object):
    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache('redis')
    def create(self, output_type, data, timeout=KMAD_JOB_TIMEOUT,
                                        http_timeout=KMAD_HTTP_TIMEOUT,
                                        poll=KMAD_POLL_INTERVAL):
        if self._url is None:
            raise ServiceError("KmadService hasn't been configured")

        start_time = time.time()

        job_id = self._create(output_type, data, http_timeout)
        _log.info("Job id: {}".format(job_id))

        while True:
            (status, error_msg) = self._status(output_type, job_id,
                                               http_timeout)
            if status == 'FAILURE':
                raise ServiceError(error_msg)
            elif status == 'SUCCESS':
                break
            else:
                now = time.time()
                if now - start_time > timeout:
                    raise TimeoutError("KMAD took too long")
                time.sleep(poll)

        result = self._result(output_type, job_id, http_timeout)

        return result

    def _create(self, output_type, data, http_timeout):
        _log.info("Creating 'KMAD {}'".format(output_type))
        _log.debug("Data: '{}'".format(data))

        url = '/'.join([self.url, 'create', output_type+'/'])
        r = requests.post(url, data=data, timeout=http_timeout)
        r.raise_for_status()

        return json.loads(r.text)['id']

    def _result(self, output_type, id_, http_timeout):
        _log.info("Getting the result for 'KMAD {}' with id '{}'".format(
            output_type, id_))

        url = '/'.join([self.url, 'result', output_type, id_])
        r = requests.get(url, stream=True, timeout=http_timeout)
        r.raise_for_status()

        return json.loads(r.text)['result']

    def _status(self, output_type, id_, http_timeout):
        _log.debug("Getting the status for 'KMAD {}' with id '{}'".format(
            output_type, id_))

        url = '/'.join([self.url, 'status', output_type, id_])
        r = requests.get(url, timeout=http_timeout)
        r.raise_for_status()

        r_text = json.loads(r.text)
        status = r_text['status']
        error_msg = r_text['message'] if 'message' in r_text else None

        return (status, error_msg)


kmad = KmadService()
