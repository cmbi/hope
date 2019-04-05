import logging
from collections import OrderedDict

from zeep import Client
from zeep.transports import Transport
from zeep.helpers import serialize_object


__all__ = ['run']


_log = logging.getLogger(__name__)


def run(wsdl_url, endpoint_url, timeout, method, *args):
    transport = Transport(timeout=timeout)
    client = Client(wsdl_url, transport=transport)
    service = client.create_service(client.service._binding.name, endpoint_url)

    _log.info("Running '{}' on url '{}' '{}' with arguments: {}".format(method, wsdl_url, endpoint_url, args))
    response = getattr(service, method)(*args)
    _log.info("Finished running '{}' on url '{}' '{}'".format(method, wsdl_url, endpoint_url))

    return serialize_object(response)
