import json
import logging
import time

import requests

from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import RecoverableServiceError, ServiceError, TimeoutError

from hope.settings import (XSSP_JOB_TIMEOUT, XSSP_HTTP_TIMEOUT,
                           XSSP_POLL_INTERVAL)


__all__ = ['xssp']


_log = logging.getLogger(__name__)


class XsspService(object):
    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache()
    def create(self, input_type, output_type, data, timeout=XSSP_JOB_TIMEOUT,
               http_timeout=XSSP_HTTP_TIMEOUT, poll=XSSP_POLL_INTERVAL):
        if self._url is None:
            raise ServiceError("XsspService hasn't been configured")

        job_id = self._create(input_type, output_type, data, http_timeout)
        _log.info("Job id: {}".format(job_id))

        start_time = time.time()

        while True:
            (status, error_msg) = self._status(input_type, output_type, job_id,
                                               http_timeout)
            if status == 'FAILURE':
                if "No hits found" in error_msg:
                    return ""
                else:
                    raise ServiceError(error_msg)
            elif status == 'SUCCESS':
                break
            else:
                now = time.time()
                if (now - start_time) > timeout:
                    raise TimeoutError("Xssp took too long")

                time.sleep(poll)

        result = self._result(input_type, output_type, job_id, http_timeout)

        return result

    def _create(self, input_type, output_type, data, http_timeout):
        _log.info("Creating '{}' from '{}'".format(output_type, input_type))
        _log.debug("Data: '{}'".format(data))

        url = '/'.join([self.url, 'create', input_type, output_type+'/'])
        payload = {'data': data}
        r = requests.post(url, data=payload, timeout=http_timeout)

        self._filter_error(r)

        return json.loads(r.text)['id']

    def _result(self, input_type, output_type, id_, http_timeout):
        _log.info("Getting the result for '{}' from '{}' with id '{}'".format(
            output_type, input_type, id_))

        url = '/'.join([self.url, 'result', input_type, output_type, id_])
        r = requests.get(url, stream=True, timeout=http_timeout)

        self._filter_error(r)

        return json.loads(r.text)['result']

    def _status(self, input_type, output_type, id_, http_timeout):
        _log.debug("Getting the status for '{}' from '{}' with id '{}'".format(
            output_type, input_type, id_))

        url = '/'.join([self.url, 'status', input_type, output_type, id_])
        r = requests.get(url, timeout=http_timeout)

        self._filter_error(r)

        r_text = json.loads(r.text)
        status = r_text['status']
        error_msg = r_text['message'] if 'message' in r_text else None

        return (status, error_msg)

    def _filter_error(self, r):
        try:
            r.raise_for_status()
        except requests.exceptions.HTTPError as e:
            if 'Gateway' in str(e):
                raise RecoverableServiceError(str(e))
            elif r.status_code == 400:
                raise ServiceError(str(e))
            else:
                raise


xssp = XsspService()
