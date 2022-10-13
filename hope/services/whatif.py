import logging
import requests
import re
import io

from hope.services.helpers import soap
from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import (ServiceError,
                                 RecoverableServiceError)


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
    def upload_pdb(self, file_contents: str):

        try:
            r = requests.post(f"{self.url}/upload_pdb/",
                              files={'pdb': io.BytesIO(bytes(file_contents, encoding='ascii'))})

        except requests.exceptions.ConnectionResetError as e:

            raise RecoverableServiceError(str(e))

        r.raise_for_status()

        return r.text

    @cm.cache()
    def call(self, method, *args):
        _log.info("Calling whatif method '{}'".format(method))

        if self._url is None:
            raise ServiceError("WhatifService hasn't been configured")

        url = f"{self.url}/{method}/"
        for arg in args:
            url += f"{arg}/"

        try:
            r = requests.get(url)

        except requests.exceptions.ConnectionResetError as e:

            raise RecoverableServiceError(str(e))

        r.raise_for_status()

        return r.json()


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

        try:
            r = requests.get(f"{self.url}/download_pdb/{ac}/")

        except requests.exceptions.ConnectionResetError as e:

            raise RecoverableServiceError(str(e))

        r.raise_for_status()

        return r.text

pdb_downloader = PdbDownloadService()
