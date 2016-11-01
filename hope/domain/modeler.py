import logging

from hope.services.whatif import whatif
from hope.services.hommod import modeling_service


_log = logging.getLogger(__name__)


def from_sequence(target_sequence, position, template_id):
    _log.info("Modeling from sequence")

    model = modeling_service.run(target_sequence, position, 'HUMAN',
                                 template_id)
    if model is None:
        return

    file_path = model['file_path']
    # Upload the model to whatif
    _log.info("Uploading model to whatif")
    with open(file_path, 'r') as f:
        model_content = f.read()
    model_ac_code = whatif.call("UploadPDB", model_content)

    return {'ac_code': model_ac_code, 'metadata': model['metadata']}
