import logging

from hope.services.whatif import whatif
from hope.services.hommod import modeling_service


_log = logging.getLogger(__name__)


def from_sequence(target_sequence, position):
    pdb_file = modeling_service.run(target_sequence, position, 'HUMAN')
    if pdb_file is None:
        return

    # Upload the model to whatif
    with open(pdb_file, 'r') as f:
        model_content = f.read()
    model_ac_code = whatif.call("UploadPDB", model_content)

    return model_ac_code
