import logging
import os
import requests
import time
from ftplib import FTP

from hope.services.types import ServiceError


_log = logging.getLogger(__name__)


class UniprotService(object):

    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    def get_dataset_entry(self, data_set, unique_id):
        if self._url is None:
            raise ServiceError("UniprotService hasn't been configured")

        _log.info("Getting '{}' entry for '{}' from uniprot".format(data_set,
                                                                    unique_id))
        url = '/'.join([self._url, data_set, '{}.xml'.format(unique_id)])
        r = requests.get(url, stream=True)
        r.raise_for_status()

        assert 'application/xml' in r.headers['content-type']

        return r.text


class HumsavarService(object):
    def __init__(self, url=None, output_dir=None):
        self._url = url
        self._output_dir = output_dir

    @property
    def output_dir(self):
        return self._output_dir

    @output_dir.setter
    def output_dir(self, output_dir):
        self._output_dir = output_dir

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    def get_humsavar(self):
        if self._url is None or self._output_dir is None:
            raise ServiceError("HumsavarService hasn't been configured")

        # Create output_dir if it doesn't exist.
        #
        # To workaround a race condition, try to create the path and if it
        # fails, only re-raise if the folder exists. In python 3.2+ makedirs has
        # an exists_ok option.
        try:
            os.makedirs(self._output_dir)
        except OSError:
            if not os.path.isdir(self._output_dir):
                raise

        # Download the file
        #
        # Only download the file again if the modified time is older than a
        # year.
        filename = os.path.join(self._output_dir, 'humsavar.txt')

        if not os.path.exists(filename):
            self._download_humsavar(filename)
        assert os.path.exists(filename)

        mtime = os.path.getmtime(filename)
        ntime = time.time()
        if ntime - mtime >= 31536000:  # one year
            self._download_humsavar(filename)

        with open(filename, 'r') as f:
            content = f.read()
        return content

    def _download_humsavar(self, filename):
        _log.info("Downloading latest humsavar.txt")

        ftp_server, ftp_filename = self._url.split('/', 1)

        ftp = FTP(ftp_server)
        ftp.login()

        with open(filename, 'wb') as f:
            ftp.retrbinary("RETR {}".format(ftp_filename), f.write, 8 * 1024)


uniprot = UniprotService()
humsavar = HumsavarService()
