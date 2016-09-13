import logging
import re
import requests
from time import sleep, time  # from style required to aid mocking

from hope.services.helpers import soap
from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError, TimeoutError


__all__ = ['go', 'clustal_omega']

_log = logging.getLogger(__name__)


class EmbossNeedleService(object):
    """
    Service wrapper around the ebi EMBOSS needleman-wunsch alignment web
    service.
    """

    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache('redis')
    def run(self, sequence_a, sequence_b, timeout=600, http_timeout=90, poll=10):
        _log.info("Calling EmbossNeedle service")

        if self._url is None:
            raise ServiceError("EmbossNeedleService hasn't been configured")

        start_time = time()

        job_id = self._run(sequence_a, sequence_b, http_timeout)
        _log.info("Job id: {}".format(job_id))

        while True:
            status = self._status(job_id, http_timeout)
            if status == 'FAILURE':
                raise ServiceError("EmbossNeedle job '{}' failed".format(job_id))
            elif status == 'NOT_FOUND':
                raise ServiceError("Job with id '{}' not found".format(job_id))
            elif status == 'FINISHED':
                break
            else:
                now = time()
                if now - start_time > timeout:
                    raise TimeoutError("EmbossWaterService took too long")
                sleep(poll)

        result = self._result(job_id, http_timeout)
        return result

    def _run(self, sequence_a, sequence_b, http_timeout):
        _log.info("Submitting emboss needle job")
        _log.debug("Sequence A: '{}'".format(sequence_a))
        _log.debug("Sequence B: '{}'".format(sequence_b))

        url = '/'.join([self.url, 'run'])
        payload = {
            'email': 'hope@cmbi.ru.nl',
            'stype': 'protein',
            'asequence': sequence_a,
            'bsequence': sequence_b,
        }
        r = requests.post(url, data=payload, timeout=http_timeout)
        r.raise_for_status()
        return r.text

    def _result(self, job_id, http_timeout):
        _log.info("Getting the result for id '{}'".format(job_id))

        url = '/'.join([self.url, 'result', job_id, 'aln'])
        r = requests.get(url, timeout=http_timeout)
        r.raise_for_status()

        # Return a dict containing the alignment in two fields.
        seqa = ""
        seqb = ""
        count = 0
        for line in r.text.split('\n'):
            if line.startswith("EMBOSS_001"):
                count += 1
                idx = line.find(" ", 21)
                if count % 2 == 0:
                    seqb += line[21:idx]
                else:
                    seqa += line[21:idx]
        result = { 'sequencea': seqa, 'sequenceb': seqb }

        return result

    def _status(self, job_id, http_timeout):
        _log.debug("Getting the status for id '{}'".format(job_id))

        url = '/'.join([self.url, 'status', job_id])
        r = requests.get(url, timeout=http_timeout)
        r.raise_for_status()
        return r.text


class EmbossWaterService(object):
    """
    Service wrapper around the ebi EMBOSS waterman alignment web service.
    """

    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache('redis')
    def run(self, sequence_a, sequence_b, timeout=600, http_timeout=90, poll=10):
        if self._url is None:
            raise ServiceError("EmbossWaterService hasn't been configured")

        start_time = time()

        job_id = self._run(sequence_a, sequence_b, http_timeout)
        _log.info("Job id: {}".format(job_id))

        while True:
            status = self._status(job_id, http_timeout)
            if status == 'FAILURE':
                raise ServiceError("EmbossWater job '{}' failed".format(job_id))
            elif status == 'NOT_FOUND':
                raise ServiceError("Job with id '{}' not found".format(job_id))
            elif status == 'FINISHED':
                break
            else:
                now = time()
                if now - start_time > timeout:
                    raise TimeoutError("EmbossWaterService took too long")
                sleep(poll)

        result = self._result(job_id, http_timeout)
        return result

    def _run(self, sequence_a, sequence_b, http_timeout):
        _log.info("Submitting emboss water job")
        _log.debug("Sequence A: '{}'".format(sequence_a))
        _log.debug("Sequence B: '{}'".format(sequence_b))

        url = '/'.join([self.url, 'run'])
        payload = {
            'email': 'hope@cmbi.ru.nl',
            'stype': 'protein',
            'asequence': sequence_a,
            'bsequence': sequence_b,
        }
        r = requests.post(url, data=payload, timeout=http_timeout)
        r.raise_for_status()
        return r.text

    def _result(self, job_id, http_timeout):
        _log.info("Getting the result for id '{}'".format(job_id))

        url = '/'.join([self.url, 'result', job_id, 'aln'])
        r = requests.get(url, timeout=http_timeout)
        r.raise_for_status()

        # Return a dict containing the alignment in two fields.
        seqa = ""
        seqb = ""
        count = 0
        for line in r.text.split('\n'):
            if line.startswith("EMBOSS_001"):
                count += 1
                idx = line.find(" ", 21)
                if count % 2 == 0:
                    seqb += line[21:idx]
                else:
                    seqa += line[21:idx]
        result = { 'sequencea': seqa, 'sequenceb': seqb }

        return result

    def _status(self, job_id, http_timeout):
        _log.debug("Getting the status for id '{}'".format(job_id))

        url = '/'.join([self.url, 'status', job_id])
        r = requests.get(url, timeout=http_timeout)
        r.raise_for_status()
        return r.text


class GoService(object):
    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache('redis')
    def call(self, method, *args, **kwargs):
        _log.info("Calling go search method '{}'".format(method))

        # TODO: Migrate to new rest service.
        return ''

        # if self._url is None:
            # raise ServiceError("GoService hasn't been configured")

        # if 'soap_timeout' not in kwargs:
            # soap_timeout = 90

        # return soap.run(self._url, soap_timeout, method, *args)



emboss_needle = EmbossNeedleService()
emboss_water = EmbossWaterService()
go = GoService()
