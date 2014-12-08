import logging

from hope.services.helpers import soap


__all__ = ['PicrService']

_log = logging.getLogger(__name__)


# TODO: Make this like other services.

class PicrService(object):
    def __init__(self, url):
        self.url = url

    def call(self, method, *args, **kwargs):
        _log.info("Calling picr method '{}'".format(method))

        if 'soap_timeout' not in kwargs:
            soap_timeout = 90

        return soap.run(self.url, soap_timeout, method, *args)
