import logging
import os
import tempfile

from hope.services.yasara import yasara_script
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


def is_structure_unstable(pdb_id):
    _log.info("Checking structure stability")
    script_filename = os.path.join(os.path.dirname(__file__), 'disorder.mcr')
    try:
        pdb_content = whatif.call('DownloadPDB', pdb_id)
        tmp_file = tempfile.NamedTemporaryFile(
            prefix='tmp_pdb_', suffix='.pdb', delete=False)
        with open(tmp_file.name, 'w') as t:
            t.write(pdb_content)
            yasara_result = yasara_script.run(script_filename, tmp_file.name, None)
        if yasara_result['n_models'] > 1:
            rmsd_ok = _check_rmsd(yasara_result)
            secondary_strct_ok = _check_secondary_strct(yasara_result)
            return not (rmsd_ok or secondary_strct_ok)
        else:
            return False
    finally:
        os.remove(tmp_file.name)


def _check_rmsd(yasara_result):
    return yasara_result['rmsd_avg'] < 5


def _check_secondary_strct(yasara_result):
    structured_perc = sum([v for k, v in yasara_result.items()
                           if k in ['helix', 'sheet', 'helixpi', 'helix310']])
    return structured_perc > 0.1
