import hashlib
import logging
import os
import tempfile
from StringIO import StringIO
from zipfile import ZipFile

import requests


__all__ = ['run_macro_pdb', 'run_macro_sequence']

_log = logging.getLogger(__name__)


class YasaraError(Exception):
    pass


# TODO: What are params for?
# TODO: docstrings, examples, etc
# TODO: Use args and kwargs instead of dict


def run_macro_pdb(script_content, pdb_content, params={}):
    payload = {
        'script': script_content,
        'pdb': pdb_content,
    }
    payload.update(params)

    sequence_hash = hashlib.md5(pdb_content).hexdigest()
    output_path = os.path.join(tempfile.gettempdir(), sequence_hash)
    if not os.path.exists(output_path):
        os.mkdir(output_path)

    return _run_macro(payload, output_path)


def run_macro_sequence(script_content, sequence, params={}):
    payload = {
        'script': script_content,
        'fasta': ">a\n" + sequence,
    }
    payload.update(params)

    sequence_hash = hashlib.md5(sequence).hexdigest()
    output_path = os.path.join(tempfile.gettempdir(), sequence_hash)
    if not os.path.exists(output_path):
        os.mkdir(output_path)

    return _run_macro(payload, output_path)


def _run_macro(payload, output_path):
    _log.info("Making remote yasara call")
    r = requests.post("http://wiws.cmbi.ru.nl:8081/cgi-bin/yasara.cgi",
                      params=payload, stream=True)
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
        _log.info("Extracting {}".format(member))
        zip_file.extract(member, path=output_path)
        extracted_files.append(os.path.join(output_path, member))

    # Check for error file
    # Yasara stores error during processing in a file and returns it in the zip
    # file. The name of the file used seems to change, or additional names are
    # added, in new releases of yasara, hence the loop.
    error_filenames = ['yasara.err', 'errorexit.txt']
    for error_filename in error_filenames:
        print error_filename
        print zip_file.namelist()
        if error_filename in zip_file.namelist():
            with open(os.path.join(output_path, error_filename), "r") as f:
                content = f.read()
            _log.error("Error running yasara: {}".format(content))
            raise YasaraError(content)

    return extracted_files
