import requests

from hope.services.types import ServiceError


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

        retries = 0
        while True:
            try:
                r = requests.get('https://files.rcsb.org/header/{}.pdb'.format(ac))
            except requests.exceptions.ConnectionError:
                if retries < self._retry:
                    retries += 1
                else:
                    raise

        r.raise_for_status()

        return r.text


rcsb = RcsbService()
