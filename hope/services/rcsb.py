import requests

from hope.services.helpers.retry import request_retrier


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

        # url might change to model_v3 if AF model v3 comes out
        url = "https://alphafold.ebi.ac.uk/files/{}-model_v2.pdb".format(ac)

        r = request_retrier.get(url)

        r.raise_for_status()

        return r.text


rcsb = RcsbService()
