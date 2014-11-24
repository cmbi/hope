import hashlib
import logging
import os

from hope.services.yasara import yasara_script


_log = logging.getLogger(__name__)


# TODO: The current scripts create all images. It would be better for the script
#       to just create a given image. This makes it easier to avoid lengthy runs
#       when images already exist.

# TODO: Don't hardcode /tmp/hope

def create_stills(pdb_content, position, mutant_code):
    assert len(mutant_code) == 3

    _log.info("Creating stills")
    script_filename = os.path.join(os.path.dirname(__file__), 'rt_stills.mcr')
    files = _create(script_filename, pdb_content, position, mutant_code)
    image_files = filter(lambda f: os.path.splitext(f)[1] == '.png', files)
    image_files = [os.path.relpath(f, '/tmp/hope') for f in image_files]
    return image_files


def create_movies(pdb_content, position, mutant_code):
    assert len(mutant_code) == 3

    _log.info("Creating movies")
    script_filename = os.path.join(os.path.dirname(__file__), 'rt_movies.mcr')
    files = _create(script_filename, pdb_content, position, mutant_code)
    image_files = filter(lambda f: os.path.splitext(f)[1] == '.gif', files)
    image_files = [os.path.relpath(f, '/tmp/hope') for f in image_files]
    return image_files


def _create(script_filename, pdb_content, position, mutant):
    script_args = {
        'pdb': pdb_content,
        'arguments': ('"fig=\'{0}{1}_\'" "mutant=\'{0}\'" ' +
                      '"target=\'{1}\'"').format(position, mutant),
    }
    output_path = hashlib.md5(pdb_content).hexdigest()
    files = yasara_script.run(script_filename, output_path, **script_args)
    return files
