import json
import logging
import os
import time

import requests

from hope.services.types import ServiceError, RecoverableServiceError
from hope.settings import HOMMOD_HTTP_TIMEOUT, HOMMOD_POLL_INTERVAL, HOMMOD_JOB_TIMEOUT
from hope.controllers.yasara import is_random_yasara_error


__all__ = ['ModelingService']

_log = logging.getLogger(__name__)


class ModelingService(object):
    def __init__(self, url=None, output_dir=None):
        self._url = url
        self._output_dir = output_dir
        if self._output_dir and not os.path.exists(self._output_dir):
            os.makedirs(self._output_dir, exist_ok=True)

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
        if self._output_dir and not os.path.exists(self._output_dir):
            os.makedirs(self._output_dir, exist_ok=True)

    def _raise_for_status_with_message(self, response: requests.Response):

        if response.status_code == 400 and "error" in response.json():
            raise ServiceError(response.json()["error"])

        response.raise_for_status()

    def run(self, user_sequence, user_position, species_id, template_id=None,
            http_timeout=HOMMOD_HTTP_TIMEOUT, poll=HOMMOD_POLL_INTERVAL):
        _log.info("Calling hommod")
        _log.debug("Sequence: {}, Position: {}".format(user_sequence, user_position))
        _log.debug("Species Id: {}, Template Id: {}".format(
            species_id, template_id))

        if user_position < 1 or user_position > len(user_sequence):
            raise ValueError("position {} out of sequence range 1-{}"
                             .format(user_position, len(user_sequence)))

        payload = {
            'sequence': user_sequence,
            'position': user_position,
            'species_id': species_id,
            'template_id': template_id
        }
        r = requests.post('{}/submit/'.format(self._url), data=payload, timeout=http_timeout)
        self._raise_for_status_with_message(r)
        job_id = r.json()['jobid']

        _log.info("Checking status")
        t0 = time.time()
        while True:
            if (time.time() - t0) >= HOMMOD_JOB_TIMEOUT:
                raise TimeoutError("hommod timed out")

            r = requests.get('{}/status/{}/'.format(self._url, job_id), timeout=http_timeout)
            if r.status_code == 200:
                status = json.loads(r.text)['status']
                _log.debug("Status for '{}': {}".format(job_id, status))
                if status == 'SUCCESS':
                    _log.info("Model job finished successully")
                    break
                elif status in ['FAILURE', 'REVOKED']:
                    msg = json.loads(r.text)['message']
                    _log.error("Model job failed for sequence {}, position {} species {} and template {}:\n{}"
                               .format(user_sequence, user_position, species_id, template_id, msg))

                    # Filter for random yasara errors:
                    if is_random_yasara_error(msg):
                        raise RecoverableServiceError(msg)
                    else:
                        raise ServiceError(msg)
                else:
                    time.sleep(poll)

        # Even though it was successful, check that it was able to create a
        # model.
        if not self._model_created(job_id, http_timeout):
            _log.info("Model couldn't be created")
            return None

        file_path = self._download_file('{}/get_model_file/{}.pdb'.format(
            self._url, job_id), http_timeout)
        if not file_path:
            return None
        metadata = self._get_metadata(job_id, http_timeout)
        return {'file_path': file_path, 'metadata': metadata}

    def _download_file(self, url, http_timeout):
        _log.info("Downloading model file")
        local_filename = os.path.join(self._output_dir, url.split('/')[-1])

        r = requests.get(url, stream=True, timeout=http_timeout)
        if r.status_code == 404:
            _log.error("Model file not found for url {}".format(url))
            return

        r.raise_for_status()

        with open(local_filename, 'wb') as f:
            for chunk in r.iter_content(chunk_size=1024):
                if chunk:
                    f.write(chunk)
                    f.flush()
        return local_filename

    def _get_metadata(self, job_id, http_timeout):
        _log.info("Getting model metadata")
        r = requests.get('{}/get_metadata/{}/'.format(self._url, job_id), timeout=http_timeout)
        r.raise_for_status()
        try:
            _log.info("Parsing metadata")
            metadata = json.loads(r.text)
        except ValueError:
            _log.error("Error parsing metadata for job with id {}".format(job_id))
            return
        return metadata

    def _model_created(self, job_id, http_timeout):
        _log.info("Checking if model was created")
        r = requests.get('{}/result/{}/'.format(self._url, job_id), timeout=http_timeout)
        r.raise_for_status()
        return json.loads(r.text)['model_created']


modeling_service = ModelingService()
