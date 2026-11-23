from time import sleep
import logging
import requests

from hope.services.helpers.retry import request_retrier


_log = logging.getLogger(__name__)


class RcsbService(object):
    def __init__(self, retry=1):
        self._retry = retry

    @property
    def retry(self):
        return self._retry

    @retry.setter
    def retry(self, retry):
        self._retry = retry

    def get_pdb_header(self, ac):

        url = "https://files.rcsb.org/header/{}.pdb".format(ac)

        r = request_retrier.get(url)

        r.raise_for_status()

        return r.text

    def get_pdb_file(self, ac):

        url = "https://files.rcsb.org/view/{}.pdb".format(ac)

        r = request_retrier.get(url)

        r.raise_for_status()

        return r.text

    def get_af_pdb_file(self, ac):

        url = "https://alphafold.ebi.ac.uk/files/{}-model_v6.pdb".format(ac)

        r = request_retrier.get(url)

        r.raise_for_status()

        return r.text

    def af_pdb_file_exists(self, ac):

        url = "https://alphafold.ebi.ac.uk/files/{}-model_v6.pdb".format(ac)

        r = request_retrier.get(url)

        if r.status_code == 404:
            return False

        elif r.status_code == 200:
            return True

        elif r.status_code == 429:  # too many requests

            sleep(10)

            return self.af_pdb_file_exists(ac)

        else:
            r.raise_for_status()

rcsb = RcsbService()
