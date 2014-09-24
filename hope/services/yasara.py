import logging
from StringIO import StringIO
from zipfile import ZipFile

import requests


_log = logging.getLogger(__name__)


class YasaraError(Exception):
    pass


# TODO: What are params for?
# TODO: Add path parameter for location to extract files.
def run_macro_pdb(script_content, pdb_content, params={}):
    payload = {
        'script': script_content,
        'pdb': pdb_content,
    }
    payload.update(params)
    return run_macro(payload)


def run_macro_sequence(script_content, sequence, params={}):
    payload = {
        'script': script_content,
        'fasta': ">a\n" + sequence,
    }
    payload.update(params)
    return run_macro(payload)


def run_macro(payload):
    _log.info("Making remote yasara call")
    r = requests.post("http://wiws.cmbi.ru.nl:8081/cgi-bin/yasara.cgi",
                      params=payload, stream=True)
    r.raise_for_status()

    # Unzip response zip file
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
        zip_file.extract(member)
        extracted_files.append(member)

    # Check for error file
    # Yasara stores error during processing in a file and returns it in the zip
    # file. The name of the file used seems to change, or additional names are
    # added, in new releases of yasara, hence the loop.
    error_filenames = ['yasara.err', 'errorexit.txt']
    for error_filename in error_filenames:
        if error_filename in zip_file.namelist():
            with open(error_filename, "r") as error_file:
                content = error_file.read()
            _log.error("Error running yasara: {}".format(content))
            raise YasaraError(content)

    return extracted_files
