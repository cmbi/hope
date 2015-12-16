import json
import logging
import os
import time

import requests

from hope.services.types import ServiceError


__all__ = ['ModelingService']

_log = logging.getLogger(__name__)


class ModelingService(object):
    def __init__(self, url=None, output_dir=None):
        self._url = url
        self._output_dir = output_dir

    @property
    def url(self):
        return self._url

    @url.setter
    def url(self, url):
        self._url = url

    @property
    def output_dir(self):
        return self._output_dir

    @output_dir.setter
    def output_dir(self, output_dir):
        self._output_dir = output_dir

    def run(self, sequence, position, species_id):
        payload = {
            'sequence': sequence,
            'position': position,
            'species_id': species_id
        }
        r = requests.post('{}/submit/'.format(self._url), data=payload)
        r.raise_for_status()
        job_id = r.json()['jobid']

        while True:
            r = requests.get('{}/status/{}/'.format(self._url, job_id))
            if r.status_code == 200:
                status = json.loads(r.text)['status']
                _log.debug("Status for '{}': {}".format(job_id, status))
                if status == 'SUCCESS':
                    break
                elif status in ['FAILURE', 'REVOKED']:
                    raise ServiceError(json.loads(r.text)['message'])
                else:
                    time.sleep(10)

        return self._download_file('{}/get_model_file/{}.pdb'.format(
            self._url, job_id))

    def _download_file(self, url):
        local_filename = os.path.join(self._output_dir, url.split('/')[-1])
        r = requests.get(url, stream=True)
        r.raise_for_status()
        if r.status_code == 404:
            return
        with open(local_filename, 'wb') as f:
            for chunk in r.iter_content(chunk_size=1024):
                if chunk:
                    f.write(chunk)
                    f.flush()
        return local_filename


modeling_service = ModelingService()
