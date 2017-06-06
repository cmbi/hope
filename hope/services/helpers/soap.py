import logging

from zeep import Client
from zeep.transports import Transport


__all__ = ['run']


# By default the suds logger outputs debug messages, which floods the console.
logging.getLogger('suds').setLevel(logging.INFO)
_log = logging.getLogger(__name__)


def run(url, timeout, method, *args):
    transport = Transport(timeout=timeout)
    client = Client(url, transport=transport)

    _log.info("Running '{}' on url '{}'".format(method, url))
    response = getattr(client.service, method)(*args)
    _log.info("Finished running '{}' on url '{}'".format(method, url))

    return response
