import logging
import requests


_log = logging.getLogger(__name__)

_UNIPROT_REST_URL = 'http://www.uniprot.org'
_HUMSAVAR_URL = "ftp://ftp.uniprot.org/pub/databases/uniprot/" +\
                "current_release/knowledgebase/complete/docs/humsavar.txt"


# TODO: Cache these functions. Perhaps a file-based cache is better?


def get_dataset_entry(data_set, unique_id):
    _log.info("Getting '{}' entry for '{}' from uniprot".format(data_set,
                                                                unique_id))
    url = '/'.join([_UNIPROT_REST_URL, data_set, '{}.xml'.format(unique_id)])
    r = requests.get(url, stream=True)
    r.raise_for_status()

    assert 'application/xml' in r.headers['content-type']

    return r.text


def get_humsavar():
    _log.info("Downloading latest humsavart.txt")
    r = requests.get(_HUMSAVAR_URL, stream=True)
    r.raise_for_status()
    return r.text
