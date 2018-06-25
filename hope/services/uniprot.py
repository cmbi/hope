import logging
import os
import re
import requests
import time
from ftplib import FTP

from hope.services.types import ServiceError, RecoverableServiceError


_log = logging.getLogger(__name__)


class UniprotService(object):

    def __init__(self, url=None, retry=1):
        self._url = url
        self._retry = retry

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @property
    def retry(self):
        return self._retry

    @retry.setter
    def retry(self, retry):
        self._retry = retry

    def get_dataset_entry(self, data_set, unique_id):
        if self._url is None:
            raise ServiceError("UniprotService hasn't been configured")

        _log.info("Getting '{}' entry for '{}' from uniprot".format(data_set,
                                                                    unique_id))
        url = '/'.join([self._url, data_set, '{}.xml'.format(unique_id)])

        retries = 0
        while True:
            try:
                r = requests.get(url, stream=True)
            except requests.exceptions.ConnectionError:
                if retries < self._retry:
                    retries += 1
                else:
                    raise

        if r.status_code in [500, 502, 503]:
            raise RecoverableServiceError(r.reason)
        else:
            r.raise_for_status()

        if 'application/xml' not in r.headers['content-type']:
            raise RecoverableServiceError("uniprot did not return xml content")

        return r.text


    def is_obsolete(self, unique_id):
        if self._url is None:
            raise ServiceError("UniprotService hasn't been configured")

        url = '/'.join([self._url, 'uniprot', unique_id])

        retries = 0
        while True:
            try:
                r = requests.get(url, stream=True)
            except requests.exceptions.ConnectionError:
                if retries < self._retry:
                    retries += 1
                else:
                    raise

        if r.status_code in [500, 502, 503]:
            raise RecoverableServiceError(r.reason)
        else:
            r.raise_for_status()

        return "This entry is obsolete" in r.text


class HumsavarService(object):
    """
    Wrapper around humsavar.txt for looking up humsavar entries by feature id.

    The humsavar file is loaded into a dictionary lookup table for fast access.
    The entire file is ~6MB so this shouldn't be an issue. If this ever grows,
    an index will be required.
    """

    def __init__(self, url=None, output_dir=None):
        self._url = url
        self._output_dir = output_dir
        self._lt = None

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

    def get_entry(self, feature_id):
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

        if self._download_required():
            self._download_humsavar()
            self._update_lookup_table()
        else:
            if self._lt is None: self._update_lookup_table()

        return self._lt[feature_id] if feature_id in self._lt else None

    def _update_lookup_table(self):
        filename = os.path.join(self._output_dir, 'humsavar.txt')

        lt = {}
        with open(filename, 'r') as f:
            content = f.read()

        re_ft = r'(\w*)\s+([A-Z0-9]{6})\s+(VAR_[0-9]{6})\s+' + \
                r'\s+p\.([A-Za-z]{3}\d+[A-Za-z]{3})\s+([A-Za-z]+)' + \
                r'\s+([\w\-]+)\s+(.*)'
        for m in re.finditer(re_ft, content):
            if not m: continue

            entry = {
                'main_gene_name': m.group(1),
                'swiss_prot_ac': m.group(2),
                'ft_id': m.group(3),
                'aa_change': m.group(4),
                'type_of_variant': m.group(5),
                'db_snp': m.group(6),
                'disease_name': m.group(7)
            }
            lt[m.group(3)] = entry
        self._lt = lt

    def _download_required(self):
        # Only download the file again if the modified time is older than a
        # year.
        filename = os.path.join(self._output_dir, 'humsavar.txt')
        if not os.path.exists(filename):
            return True
        assert os.path.exists(filename)

        mtime = os.path.getmtime(filename)
        ntime = time.time()
        if ntime - mtime >= 31536000:  # one year
            return True
        return False

    def _download_humsavar(self):
        _log.info("Downloading latest humsavar.txt")
        filename = os.path.join(self._output_dir, 'humsavar.txt')

        ftp_server, ftp_filename = self._url.split('/', 1)

        ftp = FTP(ftp_server)
        ftp.login()

        with open(filename, 'wb') as f:
            ftp.retrbinary("RETR {}".format(ftp_filename), f.write, 8 * 1024)


uniprot = UniprotService()
humsavar = HumsavarService()
