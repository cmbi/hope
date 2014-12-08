import glob
import logging
import os
import requests
import tarfile
import time
from StringIO import StringIO

from hope.services.types import ServiceError

__all__ = ['esp']

_log = logging.getLogger(__name__)


# TODO: Cache these functions. Perhaps a file-based cache is better?


class EspService(object):
    def __init__(self, url=None, output_dir=None):
        self._url = url
        self._output_dir = output_dir

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @property
    def output_dir(self):
        return self._output_dir

    @output_dir.setter
    def output_dir(self, output_dir):
        self._output_dir = output_dir

    def download(self):
        if self._url is None or self._output_dir is None:
            raise ServiceError("EspService hasn't been configured")

        _log.info("Getting ESP data")

        # Download the file
        #
        # Only download the file again if the modified time is older than a
        # year.
        #
        # TODO: Is it possible to use dogpile for this?
        filenames = glob.glob(os.path.join(self._output_dir, '*.vcf'))
        if len(filenames) == 24:
            for filename in filenames:
                mtime = os.path.getmtime(os.path.join(self._output_dir,
                                                      filename))
                ntime = time.time()
                if ntime - mtime >= 31536000:  # one year
                    filenames = self._download_esp_files()
                    break
        else:
            filenames = self._download_esp_files()
        assert len(filenames) == 24

        return filenames

    def _download_esp_files(self):
        _log.info("Downloading ESP files")

        # The esp url is unique per release. If this results in a 404, check
        # if a new release has been made and the old one removed.
        r = requests.get(self._url, stream=True)
        if r.status_code == 404:
            _log.error("ESP files not found. This might mean that a new " +
                       "release has been made and the old release removed. "
                       "New releases are given a unique URL, so the code " +
                       "will need updating if this is the case.")
        r.raise_for_status()

        tar_data = StringIO()
        for chunk in r.iter_content(512):
            tar_data.write(chunk)
        tar_data.seek(0)

        # Unpack the files
        tar_file = tarfile.open(fileobj=tar_data, mode='r:gz')
        tar_file.extractall(self._output_dir)
        filenames = [os.path.join(self._output_dir, tfn)
                     for tfn in tar_file.getnames()]
        return filenames


esp = EspService()
