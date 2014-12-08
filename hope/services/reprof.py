import logging

import requests

from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError


__all__ = ['reprof']


_log = logging.getLogger(__name__)


# TODO: Write integration tests.


class ReprofService(object):
    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    # TODO: Document what id_ is. I think it's irrelevant and perhaps optional.
    # Either randomly generate or ignore.

    @cm.cache('redis')
    def get(self, sequence, id_):
        if self._url is None:
            raise ServiceError("ReprofService hasn't been configured")

        _log.info("Getting reprof")
        _log.debug("Sequence: '{}'".format(sequence))
        _log.debug("Id '{}'".format(id_))

        # TODO: An end slash is required.
        url = '/'.join([self._url, 'reprof/'])
        payload = {'sequence': sequence, 'id': id_}
        r = requests.post(url, json=payload)
        r.raise_for_status()

        return r.json()['reprof']


reprof = ReprofService()
