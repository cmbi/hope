import logging
import requests
from time import sleep, time  # from style required to aid mocking
import xml.etree.ElementTree as ET

from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError, TimeoutError, RecoverableServiceError

from hope.settings import (INTERPRO_JOB_TIMEOUT,
                           INTERPRO_HTTP_TIMEOUT,
                           INTERPRO_POLL_INTERVAL,
                           ADMINISTRATOR_EMAIL)

_log = logging.getLogger(__name__)


class InterproService(object):
    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache()
    def run(self, sequence, timeout=INTERPRO_JOB_TIMEOUT,
                            http_timeout=INTERPRO_HTTP_TIMEOUT,
                            poll=INTERPRO_POLL_INTERVAL):
        if self._url is None:
            raise ServiceError("InterproService hasn't been configured")

        start_time = time()

        job_id = self._run(sequence, http_timeout)
        _log.info("Job id: {}".format(job_id))

        while True:
            status = self._status(job_id, http_timeout)
            if status == 'FAILURE':
                # Check for a serverside error description:
                url = '/'.join([self.url, 'result', job_id, 'xml'])
                try:
                    r = requests.get(url, timeout=http_timeout)
                except requests.exceptions.ConnectTimeout:
                    raise RecoverableServiceError("timeout connecting with interpro")
                self._check_error(r.text)

                if InterproService._is_usable_output(r.text):
                    # sometimes, interpro returns FAILURE, while it actually returns output
                    return r.text

                raise ServiceError("Interpro job '{}' failed: {}".format(job_id, r.text))
            elif status == 'NOT_FOUND':
                job_id = self._run(sequence, http_timeout)
                _log.info("Job id: {}".format(job_id))
            elif status == 'FINISHED':
                break
            else:
                now = time()
                if now - start_time > timeout:
                    raise TimeoutError("Interpro took too long")
                sleep(poll)

        result = self._result(job_id, http_timeout)
        return result

    def _run(self, sequence, http_timeout):
        _log.info("Submitting interpro job")
        _log.debug("Sequence: '{}'".format(sequence))

        url = '/'.join([self.url, 'run'])
        payload = {'email': ADMINISTRATOR_EMAIL,
                   'goterms': True,
                   'pathways': False,
                   'sequence': sequence}

        _log.debug("calling POST on '{}' with data={}".format(url, payload))

        try:
            r = requests.post(url, data=payload, timeout=http_timeout)
        except requests.exceptions.ConnectTimeout:
            raise RecoverableServiceError("timeout connecting with interpro")
        if r.status_code != 200:
            self._check_error(r.text)
        r.raise_for_status()
        return r.text

    def _result(self, job_id, http_timeout):
        _log.info("Getting the result for id '{}'".format(job_id))

        url = '/'.join([self.url, 'result', job_id, 'xml'])
        try:
            r = requests.get(url, timeout=http_timeout)
        except requests.exceptions.ConnectTimeout:
            raise RecoverableServiceError("timeout connecting with interpro")
        if r.status_code != 200:
            self._check_error(r.text)
        r.raise_for_status()
        return r.text

    def _status(self, job_id, http_timeout):
        _log.debug("Getting the status for id '{}'".format(job_id))

        url = '/'.join([self.url, 'status', job_id])
        try:
            r = requests.get(url, timeout=http_timeout)
        except requests.exceptions.ConnectTimeout:
            raise RecoverableServiceError("timeout connecting with interpro")
        if r.status_code != 200:
            self._check_error(r.text)
        r.raise_for_status()
        return r.text

    def _check_error(self, response_text):
        if len(response_text) <= 0:
            raise RecoverableServiceError("empty response")

        try:
            x = ET.fromstring(response_text)
        except ET.ParseError:
            raise RecoverableServiceError("received unparsable response from server: \"{}\"".format(response_text))
        if x.tag == 'error':
            desc = x.find('./description')
            raise ServiceError(desc.text)

    @staticmethod
    def _is_usable_output(response_text):
        try:
            x = ET.fromstring(response_text)

        except ET.ParseError:
            return False

        _log.debug("x.tag is {}".format(x.tag))

        return x.tag == "{http://www.ebi.ac.uk/interpro/resources/schemas/interproscan5}protein-matches"



interpro = InterproService()
