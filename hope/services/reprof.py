import json
import logging

import requests


__all__ = ['get_reprof']


_REPROF_REST_URL = 'http://cmbi23.cmbi.umcn.nl:8014/api'
_log = logging.getLogger(__name__)


def get_reprof(sequence, id_):
    _log.info("Getting reprof")
    _log.debug("Sequence: '{}'".format(sequence))
    _log.debug("Id '{}'".format(id_))

    url = '/'.join([_REPROF_REST_URL, 'reprof'])
    payload = {'sequence': sequence, 'id': id_}
    r = requests.post(url, data=payload)
    r.raise_for_status()

    return json.loads(r.text)['reprof']
