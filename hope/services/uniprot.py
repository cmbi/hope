import logging
import requests

from hope.services.types import ServiceError


_log = logging.getLogger(__name__)


# TODO: Cache these functions. Perhaps a file-based cache is better?

class UniprotService(object):

    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    # TODO: Document this function. What are the params?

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
    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    def get_humsavar(self):
        if self._url is None:
            raise ServiceError("HumsavarService hasn't been configured")

        _log.info("Downloading latest humsavart.txt")
        r = requests.get(self._url, stream=True)
        r.raise_for_status()
        return r.text

uniprot = UniprotService()
humsavar = HumsavarService()
