import logging
import time

from hope.services.helpers import soap
from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError, TimeoutError


__all__ = ['MrsBlastService', 'MrsSearchService']

_log = logging.getLogger(__name__)


class MrsBlastService(object):
    def __init__(self, url):
        self.url = url

    @cm.cache('redis')
    def blast(self, sequence, databank, timeout=600, soap_timeout=90, poll=10):
        _log.info("Blasting '{}'".format(databank))
        _log.debug("Sequence: {}".format(sequence))

        start_time = time.time()

        job_id = self._blast(sequence, databank, soap_timeout)
        _log.info("Job id: {}".format(job_id))

        while True:
            status = self._get_blast_status(job_id, soap_timeout)
            if status == 'error':
                error = self._get_blast_error(job_id, soap_timeout)
                raise ServiceError(error)
            elif status == 'finished':
                break
            else:
                now = time.time()
                if now - start_time > timeout:
                    raise TimeoutError("mrs blast took too long")
                time.sleep(poll)

        blast_results = self._get_blast_result(job_id, soap_timeout)
        return blast_results

    def _blast(self, sequence, databank, soap_timeout):
        job_id = soap.run(self.url, soap_timeout, "Blast", sequence, "blastp",
                          databank)
        return job_id

    def _get_blast_status(self, job_id, soap_timeout):
        status = soap.run(self.url, soap_timeout, "BlastJobStatus", job_id)
        return status

    def _get_blast_result(self, job_id, soap_timeout):
        results = soap.run(self.url, soap_timeout, "BlastJobResult", job_id)
        return results

    def _get_blast_error(self, job_id, soap_timeout):
        error = soap.run(self.url, soap_timeout, "BlastJobError", job_id)
        return error


class MrsSearchService(object):
    def __init__(self, url):
        self.url = url

    @cm.cache('redis')
    def call(self, method, *args, **kwargs):
        _log.info("Calling mrs search method '{}'".format(method))

        if 'soap_timeout' not in kwargs:
            soap_timeout = 90

        return soap.run(self.url, soap_timeout, method, *args)
