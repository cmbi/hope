import json
import logging
import os
import shutil
import time
from io import BytesIO
from zipfile import ZipFile

import requests

from hope.services.types import ServiceError, RecoverableServiceError
from hope.controllers.yasara import is_random_yasara_error

__all__ = ['ScriptService']

_log = logging.getLogger(__name__)


class ScriptService(object):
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

    def run(self, script_file, data_file, script_args):
        _log.info("Calling yascript: script='{}' data='{}' args='{}'".format(
            script_file, data_file, script_args))
        assert os.path.exists(script_file)
        assert os.path.exists(data_file)

        payload = {'script_args': script_args}
        files = {'script_file': open(script_file, 'rb'),
                 'pdb_file': open(data_file, 'rb')}

        url = '{}/run/'.format(self._url)
        _log.debug("Calling yascript at: '{}'".format(url))
        r = requests.post(url, data=payload, files=files)
        r.raise_for_status()

        job_id = json.loads(r.text)['id']

        while True:
            r = requests.get('{}/status/{}/'.format(self._url, job_id))
            if r.status_code == 200:
                status = json.loads(r.text)['status']
                _log.debug("Status for '{}': {}".format(job_id, status))
                if status == 'SUCCESS':
                    break
                elif status in ['FAILURE', 'REVOKED']:
                    raise Exception(json.loads(r.text)['message'])
                else:
                    time.sleep(10)

        r = requests.get('{}/result/{}.zip'.format(self._url, job_id),
                         stream=True)
        r.raise_for_status()

        unzip_path = os.path.join(self._output_dir, job_id)
        _log.debug("Result will be extracted to '{}'".format(unzip_path))

        os.makedirs(unzip_path, exist_ok=True)

        return self._unzip_result(r, unzip_path, script_file, data_file, script_args)

    def _unzip_result(self, response, output_path, script_file, data_file, script_args):
        # Unzip response zip file to a unique folder in the system's tmp folder.
        _log.info("Unzipping response")
        zip_data = BytesIO()
        for chunk in response.iter_content(512):
            zip_data.write(chunk)

        zip_file = ZipFile(zip_data)
        if len(zip_file.namelist()) == 0:
            raise ServiceError("Zip file returned from yasara is empty")

        extracted_files = []
        for member in zip_file.namelist():
            filename = os.path.basename(member)
            # Skip directories. This puts all files in the root of output_dir,
            # avoiding the yasara-tmp-xxxx folder created by the service.
            if not filename:
                continue

            # Copy file (taken from zipfile's extract)
            source = zip_file.open(member)
            target = open(os.path.join(output_path, filename), "wb")
            _log.info("Extracting {}".format(os.path.join(output_path,
                                                          filename)))
            with source, target:
                shutil.copyfileobj(source, target)
            extracted_files.append(os.path.join(output_path, filename))

        # Check for error file
        # Yasara stores error during processing in a file and returns it in the
        # zip file. The name of the file used seems to change, or additional
        # names are added, in new releases of yasara, hence the loop.
        error_filenames = ['yasara.err', 'errorexit.txt']
        for error_filename in error_filenames:
            error_filepath = os.path.join(output_path, error_filename)
            if error_filepath in extracted_files:
                with open(error_filepath, "r") as f:
                    content = f.read()
                    _log.error("Error running yasara with script {}, data {} and arguments {}:\n{}"
                               .format(script_file, data_file, script_args, content))

                    # Filter for random yasara errors:
                    if is_random_yasara_error(content):
                        raise RecoverableServiceError(content)
                    else:
                        raise ServiceError(content)

        log_filepath = os.path.join(output_path, "yasara.log")
        if log_filepath in extracted_files:
            with open(log_filepath, 'rt') as f:
                for line in f:
                    _log.info(line)

        return extracted_files


yasara_script = ScriptService()
