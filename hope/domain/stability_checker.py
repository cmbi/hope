import json
import logging
import os
import tempfile

from hope.services.yasara import yasara_script
from hope.services.whatif import pdb_downloader
from hope.services.types import ServiceError


_log = logging.getLogger(__name__)


def is_structure_unstable(pdb_id):
    _log.info("Checking structure stability for PDB id: {}".format(pdb_id))
    script_filename = os.path.join(os.path.dirname(__file__), 'disorder.mcr')
    result = False
    _log.debug("PDB id: {}".format(pdb_id))
    tmp_file = tempfile.NamedTemporaryFile(
        prefix='tmp_pdb_', suffix='.pdb', delete=False)
    pdb_content = pdb_downloader.download(pdb_id)
    with open(tmp_file.name, 'w') as t:
        t.write(pdb_content)
    try:
        response = yasara_script.run(script_filename, tmp_file.name, None)
    except ServiceError as e:
        raise ServiceError(
            "Error while running stability check on {}: {}"
            .format(pdb_id, str(e)))
    finally:
        if os.path.exists(tmp_file.name):
            os.remove(tmp_file.name)

    json_path = [x for x in response if x.endswith('.json')]
    if len(json_path) == 1:
        json_path = json_path[0]
        try:
            if os.path.exists(json_path):
                with open(json_path) as a:
                    yasara_result = json.load(a)
                result = _is_unstable(yasara_result)
        except ValueError as e:
            # json.load raises a ValueError when no JSON object can be decoded
            _log.error("an exception occurred while running the disorder script on pdb entry {}:\n{}"
                       .format(pdb_id, str(e)))
        finally:
            if os.path.exists(json_path):
                try:
                    os.remove(json_path)
                except OSError:
                    pass
    else:
        for path in json_path:
            os.remove (path)

    return result


def _is_unstable(yasara_result):
    result = False
    if yasara_result['n_models'] > 1:
        rmsd_ok = _check_rmsd(yasara_result)
        secondary_strct_ok = _check_secondary_strct(yasara_result)
        # both rmsd and secondary strct checks have to be false
        # for the result to be false
        result = not (rmsd_ok or secondary_strct_ok)
    return result


def _check_rmsd(yasara_result):
    return yasara_result['rmsd_avg'] < 5


def _check_secondary_strct(yasara_result):
    structured_perc = sum([v for k, v in list(yasara_result.items())
                           if k in ['helix', 'sheet', 'helixpi', 'helix310']])
    return structured_perc > 10
