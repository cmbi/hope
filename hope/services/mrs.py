import logging
import time

from hope.services.helpers import soap
from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError, RecoverableServiceError, TimeoutError

from hope.settings import (MRS_BLAST_JOB_TIMEOUT,
                           MRS_BLAST_SOAP_TIMEOUT,
                           MRS_BLAST_POLL_INTERVAL,
                           MRS_SEARCH_SOAP_TIMEOUT)


__all__ = ['mrs_blast', 'mrs_search']

_log = logging.getLogger(__name__)


class MrsBlastService(object):
    def __init__(self, wsdl_url=None, endpoint_url=None):
        self._wsdl_url = wsdl_url
        self._endpoint_url = endpoint_url

    @property
    def wsdl_url(self):
        return self._wsdl_url

    @wsdl_url.setter
    def wsdl_url(self, url):
        self._wsdl_url = url

    @property
    def endpoint_url(self):
        return self._endpoint_url

    @endpoint_url.setter
    def endpoint_url(self, url):
        self._endpoint_url = url

    def blast(self, sequence, databank, timeout=MRS_BLAST_JOB_TIMEOUT, soap_timeout=MRS_BLAST_SOAP_TIMEOUT, poll=MRS_BLAST_POLL_INTERVAL):
        _log.info("Blasting '{}'".format(databank))
        _log.debug("Sequence: {}".format(sequence))

        if self._wsdl_url is None or self._endpoint_url is None:
            raise ServiceError("MrsBlastService hasn't been configured")

        start_time = time.time()

        job_id = self._blast(sequence, databank, soap_timeout)
        _log.info("Job id: {}".format(job_id))

        while True:
            status = self._get_blast_status(job_id, soap_timeout)
            if status == 'error':
                error = self._get_blast_error(job_id, soap_timeout)
                raise ServiceError(error)
            elif status == 'unknown':
                raise RecoverableServiceError("status is unknown")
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
        job_id = soap.run(self._wsdl_url, self._endpoint_url, soap_timeout, "Blast", sequence, "blastp",
                          databank, {'lowComplexityFilter': False})
        return job_id

    def _get_blast_status(self, job_id, soap_timeout):
        status = soap.run(self._wsdl_url, self._endpoint_url, soap_timeout, "BlastJobStatus", job_id)
        return status

    def _get_blast_result(self, job_id, soap_timeout):
        results = soap.run(self._wsdl_url, self._endpoint_url, soap_timeout, "BlastJobResult", job_id)
        return results

    def _get_blast_error(self, job_id, soap_timeout):
        error = soap.run(self._wsdl_url, self._endpoint_url, soap_timeout, "BlastJobError", job_id)
        return error


class MrsSearchService(object):
    def __init__(self, wsdl_url=None, endpoint_url=None):
        self._wsdl_url = wsdl_url
        self._endpoint_url = endpoint_url

    @property
    def wsdl_url(self):
        return self._wsdl_url

    @wsdl_url.setter
    def wsdl_url(self, url):
        self._wsdl_url = url

    @property
    def endpoint_url(self):
        return self._endpoint_url

    @endpoint_url.setter
    def endpoint_url(self, url):
        self._endpoint_url = url

    @cm.cache()
    def call(self, method, *args, **kwargs):
        _log.info("Calling mrs search method '{}'".format(method))

        if self._wsdl_url is None or self._endpoint_url is None:
            raise ServiceError("MrsSearchService hasn't been configured")

        if 'soap_timeout' not in kwargs:
            soap_timeout = MRS_SEARCH_SOAP_TIMEOUT

        try:
            return soap.run(self._wsdl_url, self._endpoint_url, soap_timeout, method, *args)
        except Exception as e:
            raise ServiceError(str(e)) from e


mrs_blast = MrsBlastService()
mrs_search = MrsSearchService()
