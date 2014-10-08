import logging

from hope.services.helpers import soap


__all__ = ['WhatifService']

_log = logging.getLogger(__name__)


class WhatifService(object):
    def __init__(self, url):
        self.url = url

    def call(self, method, *args, **kwargs):
        _log.info("Calling whatif method '{}'".format(method))

        if 'soap_timeout' not in kwargs:
            soap_timeout = 90

        return soap.run(self.url, soap_timeout, method, *args)
