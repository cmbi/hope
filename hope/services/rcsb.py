import requests

from hope.services.types import ServiceError


def get_pdb_header(ac):
    try:
        r = requests.get('https://files.rcsb.org/header/{}.pdb'.format(ac))
        r.raise_for_status()
    except ConnectionError as e:
        raise ServiceError(str(e))

    return r.text
