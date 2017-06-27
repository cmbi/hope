import logging

from hope.services.helpers import soap
from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import (ServiceError,
                                 RecoverableServiceError)

from hope.settings import WHATIF_SOAP_TIMEOUT


__all__ = ['whatif']

_log = logging.getLogger(__name__)


class WhatifService(object):
    def __init__(self, url=None):
        self.url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache('redis')
    def call(self, method, *args, **kwargs):
        _log.info("Calling whatif method '{}'".format(method))

        if self._url is None:
            raise ServiceError("WhatifService hasn't been configured")

        if 'soap_timeout' not in kwargs:
            soap_timeout = WHATIF_SOAP_TIMEOUT

        try:
            response = soap.run(self.url, soap_timeout, method, *args)
        except Exception as e:
            if 'WHAT IF is not ready, please resubmit' in str(e):
                raise RecoverableServiceError(str(e))
            else:
                raise ServiceError(str(e))

        return response


whatif = WhatifService()
