import logging
import os
import shutil
from StringIO import StringIO
from zipfile import ZipFile

import requests

from hope.services.types import ServiceError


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

    def run(self, script_filename, output_path, **kwargs):
        """
        Runs the script given by :param:`script_filename` on the remote yasara
        web service.

        The yasara web service returns a zip file containing the files created
        from the given script. These files are extracted to
        :param:`output_path`, which is relative `output_dir`; a list of all
        extracted files are returned.

        All :param:`kwargs` arguments are arguements for the given script and
        are passed on to the web service.

        :param script_filename: the filename to the script; a ValueError is
                                raised if it can't be found.
        :param kwargs: arguments for the given script.
        :returns: a list of files created by the script.
        """
        if self._url is None or self._output_dir is None:
            raise ServiceError("ScriptService hasn't been configured")

        if not os.path.exists(script_filename):
            raise ServiceError("Script '{}' not found".format(script_filename))
        with open(script_filename, 'r') as f:
            script_content = f.read()

        output_path = os.path.join(self._output_dir, output_path)
        _log.debug("Yasara result files will be saved to '{}'".format(
            output_path))
        # To workaround a race condition, try to create the path and if it
        # fails, only re-raise if the folder exists. In python 3.2+ makedirs has
        # an exists_ok option.
        try:
            os.makedirs(output_path)
        except OSError:
            if not os.path.isdir(output_path):
                raise

        payload = kwargs
        payload.update({'script': script_content})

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
            error_filepath = os.path.join(self.output_dir, error_filename)
            if error_filepath in extracted_files:
                with open(error_filepath, "r") as f:
                    content = f.read()
                _log.error("Error running yasara: {}".format(content))
                raise ServiceError(content)
        return extracted_files


yasara_script = ScriptService()
