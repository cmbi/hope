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


rcsb = RcsbService()
