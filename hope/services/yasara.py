import hashlib
import logging
import os
import shutil
from StringIO import StringIO
from zipfile import ZipFile

import requests


__all__ = ['YasaraService']

_log = logging.getLogger(__name__)


class YasaraError(Exception):
    pass


class YasaraService(object):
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

    def model_from_sequence(self, sequence, position, target_identity, *args,
                            **kwargs):
        """
        Build a homology model for the target :param:`sequence`.

        :param:`kwargs` is passed directly to yasara as script parameters.
        """
        if self._url is None or self._output_dir is None:
            raise ValueError("YasaraService hasn't been configured")

        script_content = self._get_script(target_identity)
        payload = {
            'script': script_content,
            'fasta': ">a\n" + sequence,
            'arguments': 'position={}'.format(position),
        }
        payload.update(kwargs)

        sequence_hash = hashlib.md5(sequence).hexdigest()
        output_path = os.path.join(self.output_dir, sequence_hash)
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        return self._run_macro(payload, output_path)

    def model_from_pdb(self, pdb_content, position, target_identity, *args,
                       **kwargs):
        """
        Build a homology model for the target :param:`pdb_content`.

        :param:`kwargs` is passed directly to yasara as script parameters.
        """
        if self._url is None or self._output_dir is None:
            raise ValueError("YasaraService hasn't been configured")

        script_content = self._get_script(target_identity)
        payload = {
            'script': script_content,
            'pdb': pdb_content,
            'arguments': 'position={}'.format(position),
        }
        payload.update(kwargs)

        sequence_hash = hashlib.md5(pdb_content).hexdigest()
        output_path = os.path.join(self.output_dir, sequence_hash)
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        return self._run_macro(payload, output_path)

    def _run_macro(self, payload, output_path):
        _log.info("Making remote yasara call")
        r = requests.post(self.url, data=payload, stream=True)
        r.raise_for_status()

        # Unzip response zip file to a unique folder in the system's tmp folder.
        _log.info("Unzipping response")
        zip_data = StringIO()
        for chunk in r.iter_content(512):
            zip_data.write(chunk)

        zip_file = ZipFile(zip_data)
        if len(zip_file.namelist()) == 0:
            raise YasaraError("Zip file returned from yasara is empty")

        extracted_files = []
        for member in zip_file.namelist():
            filename = os.path.basename(member)
            # Skip directories. This puts all files in the root of output_dir,
            # avoiding the yasara-tmp-xxxx folder created by the service.
            if not filename:
                continue

            # Copy file (taken from zipfile's extract)
            source = zip_file.open(member)
            target = file(os.path.join(output_path, filename), "wb")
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
                _log.error("Error running yasara: {}".format(content))
                raise YasaraError(content)
        return extracted_files

    def _get_script(self, target_identity):
        # Use the fast macro if the identity of the hit is over 90%
        if target_identity >= 90:
            _log.debug("Using fast macro for modeling")
            script_filename = os.path.join(os.path.dirname(__file__),
                                           'hm_hopefast.mcr')
        else:
            _log.debug("Using default macro for modeling")
            script_filename = os.path.join(os.path.dirname(__file__),
                                           'hm_hope.mcr')
        assert os.path.exists(script_filename)
        with open(script_filename, 'r') as f:
            script_content = f.read()
        return script_content


yasara = YasaraService()
