import logging

from hope.services.helpers import soap
from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError


__all__ = ['go']

_log = logging.getLogger(__name__)


class GoService(object):
    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache('redis')
    def call(self, method, *args, **kwargs):
        _log.info("Calling go search method '{}'".format(method))

        if self._url is None:
            raise ServiceError("GoService hasn't been configured")

        if 'soap_timeout' not in kwargs:
            soap_timeout = 90

        return soap.run(self._url, soap_timeout, method, *args)


go = GoService()
