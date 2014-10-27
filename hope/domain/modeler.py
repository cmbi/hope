import logging
import os

from hope.services.yasara import yasara
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


def build_model(target_seq, template_seq, mutation_position, target_identity):
    """
    Builds a homology model for :param:`target_seq` using :param:`template_seq`
    as a template.

    The model is uploaded to whatif and the whatif accession code returned.

    :param target_seq: The target sequence for homology modeling.
    :param template_seq: The template sequence for homology modeling.
    :param mutation_position: The position of the mutation within
           :param:`target_seq`.
    :param target_identity: The similarity identity of the
           :param:`target_seq`.
    :returns: str -- the whatif accession code for the model.
    """
    _log.info("Building model")

    extracted_files = yasara.model_from_sequence(target_seq, mutation_position,
                                                 target_identity)

    # The model is saved to target.pdb in the output folder.
    target_files = filter(lambda f: 'target.pdb' in os.path.basename(f),
                          extracted_files)
    if len(target_files) != 1:
        raise Exception("target.pdb not found in yasara output.")

    if not os.path.exists(target_files[0]):
        raise Exception("'{}' not found".format(target_files[0]))

    with open(target_files[0], 'r') as f:
        model_content = f.read()

    # Upload the model
    model_ac_code = whatif.call("UploadPDB", model_content)
    return model_ac_code
