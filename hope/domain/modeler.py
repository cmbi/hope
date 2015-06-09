import hashlib
import logging
import os
import tempfile

from hope.services.whatif import whatif
from hope.services.yasara import yasara_script


_log = logging.getLogger(__name__)


def from_sequence_old(target_sequence, position, target_identity):
    """
    Build a homology model for the target :param:`sequence`.
    """
    script_filename = _get_script_filename(target_identity)
    script_args = {
        'fasta': ">a\n{}".format(target_sequence),
        'arguments': 'position={}'.format(position),
    }

    output_path = hashlib.md5(target_sequence).hexdigest()
    extracted_files = yasara_script.run(script_filename, output_path,
                                        **script_args)
    return _process_result(extracted_files)


def from_sequence(target_sequence, position, target_identity):
    script_filename = _get_script_filename(target_identity)

    # TODO: System expects target.fasta so that target.pdb is created.

    # Write the sequence to a fasta file
    tmp_file = tempfile.NamedTemporaryFile(prefix='tmp_fasta_', suffix='.fasta',
                                           delete=False)
    try:
        tmp_file.write(">a\n")
        tmp_file.write(target_sequence)
        tmp_file.close()

        args = 'position=\'{}\''.format(position)
        files = yasara_script.run(script_filename, tmp_file.name, args)
        return _process_result(files)
    finally:
        os.remove(tmp_file.name)


def from_pdb_old(target_pdb_content, position, target_identity):
    """
    Build a homology model for the target :param:`pdb_content`.
    """
    script_filename = _get_script_filename(target_identity)
    script_args = {
        'pdb': target_pdb_content,
        'arguments': 'position={}'.format(position),
    }
    output_path = hashlib.md5(target_pdb_content).hexdigest()
    extracted_files = yasara_script.run(script_filename, output_path,
                                        **script_args)
    return _process_result(extracted_files)


def from_pdb(target_pdb_content, position, target_identity):
    script_filename = _get_script_filename(target_identity)

    # Write the sequence to a fasta file
    tmp_file = tempfile.NamedTemporaryFile(prefix='tmp_pdb_', suffix='.pdb',
                                           delete=False)
    try:
        tmp_file.write(target_pdb_content)
        tmp_file.close()

        args = 'position=\'{}\''.format(position)
        files = yasara_script.run(script_filename, tmp_file.name, args)
        return _process_result(files)
    finally:
        os.remove(tmp_file.name)


def _get_script_filename(target_identity):
    # Use the fast macro if the identity of the hit is over 90%
    if target_identity >= 90:
        _log.debug("Using fast macro for modeling")
        script_filename = os.path.join(os.path.dirname(__file__),
                                       'hm_hopefast.mcr')
    else:
        _log.debug("Using default macro for modeling")
        script_filename = os.path.join(os.path.dirname(__file__),
                                       'hm_hope.mcr')
    assert os.path.exists(script_filename), "Script '{}' not found".format(
        script_filename)
    return script_filename


def _process_result(extracted_files):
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
