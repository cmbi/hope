import logging
import os
import tempfile

from hope.services.yasara import yasara_script


_log = logging.getLogger(__name__)


def create_stills(pdb_content, position, mutant_code):
    assert len(mutant_code) == 3

    _log.info("Creating stills")
    script_filename = os.path.join(os.path.dirname(__file__), 'rt_stills.mcr')
    files = _create(script_filename, pdb_content, position, mutant_code)
    image_files = filter(lambda f: os.path.splitext(f)[1] == '.png', files)
    return image_files


def create_movies(pdb_content, position, mutant_code):
    assert len(mutant_code) == 3

    _log.info("Creating movies")
    script_filename = os.path.join(os.path.dirname(__file__), 'rt_movies.mcr')
    files = _create(script_filename, pdb_content, position, mutant_code)
    image_files = filter(lambda f: os.path.splitext(f)[1] == '.gif', files)
    return image_files


def _create(script_filename, pdb_content, position, mutant):
    # Write the pdb content to a temporary file
    tmp_file = tempfile.NamedTemporaryFile(prefix='tmp_pdb_', suffix='.pdb',
                                           delete=False)
    try:
        tmp_file.write(pdb_content)
        tmp_file.close()

        args = 'fig=\'{0}{1}_\' mutant=\'{0}\' target=\'{1}\''.format(position,
                                                                      mutant)
        files = yasara_script.run(script_filename, tmp_file.name, args)
        return files
    finally:
        os.remove(tmp_file.name)
