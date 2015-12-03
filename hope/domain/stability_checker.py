import logging
import os

from hope.services.yasara import yasara_script
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


def is_structure_unstable(pdb_id):
    _log.info("Checking structure stability")
    script_filename = os.path.join(os.path.dirname(__file__), 'disorder.mcr')
    pdb_content = whatif.call('DownloadPDB', pdb_id)

    yasara_result = yasara_script.run(script_filename, pdb_content)

    rmsd_ok = _check_rmsd(yasara_result)
    secondary_strct_ok = _check_secondary_strct(yasara_result)

    return not (rmsd_ok and secondary_strct_ok)


def _check_rmsd(yasara_result):
    return yasara_result['rmsd_avg'] < 5


def _check_secondary_strct(yasara_result):
    structured_perc = sum([v for k, v in yasara_result.items()
                           if k in ['helix', 'sheet', 'helixpi', 'helix310']])
    return structured_perc > 0.1
