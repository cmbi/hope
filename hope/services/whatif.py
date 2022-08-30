import logging
import requests
import re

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

    @cm.cache()
    def call(self, method, *args, **kwargs):
        _log.info("Calling whatif method '{}'".format(method))

        if self._url is None:
            raise ServiceError("WhatifService hasn't been configured")

        if 'soap_timeout' not in kwargs:
            soap_timeout = WHATIF_SOAP_TIMEOUT

        try:
            response = soap.run('{}/wsdl'.format(self.url), self.url, soap_timeout, method, *args)
        except Exception as e:
            if 'WHAT IF is not ready, please resubmit' in str(e):
                raise RecoverableServiceError(str(e))

            elif "502 Bad Gateway" in str(e):
                raise RecoverableServiceError(str(e))

            elif "Error executing WHAT IF command" in str(e):
                raise RecoverableServiceError(str(e))

            else:
                raise ServiceError("{} for {} with args={} and kwargs={}".format(e, method, args, kwargs))

        return response


whatif = WhatifService()


class PdbDownloadService(object):
    def __init__(self, url=None):
        self.url = url
        self._rtag = r'\s*\<\/?\w+.*?\/?\>\s*'

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    def _remove_tags(self, content):
        return re.sub(self._rtag, '', content)

    def download(self, ac):
        r = requests.get('{}/rest/DownloadPDB/id/{}/'.format(self.url, ac))
        text = self._remove_tags(r.text)

        if text.startswith('Could not load file '):
            raise ServiceError(text)

        r.raise_for_status()

        return text

pdb_downloader = PdbDownloadService()
