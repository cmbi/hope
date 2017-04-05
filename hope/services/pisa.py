import logging
import requests

from hope.services.helpers.cache import cache_manager as cm
from hope.services.types import ServiceError
from hope.trottle import trottle_calls


__all__ = ['pisa']

_log = logging.getLogger(__name__)


pisa_trottle = trottle_calls(50)

class PisaService(object):
    def __init__(self, url=None):
        self._url = url

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @cm.cache('redis')
    @pisa_trottle
    def get_interfaces(self, pdb_codes):
        if self._url is None:
            raise ServiceError("PisaService hasn't been configured")

        _log.info("Getting interfaces for '{}' from pisa".format(
            ','.join(pdb_codes)))

        url = '{}/interfaces.pisa?{}'.format(self._url, ','.join(pdb_codes))
        r = requests.get(url, stream=True)
        r.raise_for_status()
        return r.text

    @cm.cache('redis')
    @pisa_trottle
    def get_assemblies_xml(self, pdb_codes):
        if self._url is None:
            raise ServiceError("PisaService hasn't been configured")

        _log.info("Getting XML assembles for '{}' from pisa".format(
            ','.join(pdb_codes)))

        url = '{}/multimers.pisa?{}'.format(self._url, ','.join(pdb_codes))
        r = requests.get(url, stream=True)
        r.raise_for_status()
        return r.text

    @cm.cache('redis')
    @pisa_trottle
    def get_assembly_pdb(self, pdb_code, set_num, assembly_num):
        if self._url is None:
            raise ServiceError("PisaService hasn't been configured")

        _log.info("Getting PDB assembles for '{}' from pisa".format(pdb_code))

        url = '{}/multimer.pdb?{}:{},{}'.format(self._url, pdb_code, set_num,
                                                assembly_num)
        r = requests.get(url, stream=True)
        r.raise_for_status()

        if 'ATOM' not in r.text:
            raise ServiceError(r.text)

        return r.text

pisa = PisaService()
