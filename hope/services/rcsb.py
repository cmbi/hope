import requests


def get_pdb_header(ac):
    r = requests.get('https://files.rcsb.org/header/{}.pdb'.format(ac))
    r.raise_for_status()

    return r.text
