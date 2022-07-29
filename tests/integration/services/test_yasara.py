from tempfile import mkdtemp, mkstemp
import os
import shutil

from nose.tools import with_setup

from hope.services.yasara import yasara_script
from hope.settings import YASARA_URL


def setup():
    yasara_script.output_dir = mkdtemp()
    yasara_script.url = YASARA_URL


def teardown():
    if os.path.isdir(yasara_script.output_dir):
        shutil.rmtree(yasara_script.output_dir)


@with_setup(setup, teardown)
def test_list():

    script_file, script_path = mkstemp()
    os.close(script_file)

    data_file, data_path = mkstemp()
    os.close(data_file)

    with open(script_path, 'w') as f:
        f.write("LoadPDB 101m, download=yes\n")

    with open(data_path, 'w') as f:
        f.write("")

    try:
        result = yasara_script.run(script_path, data_path, [])
    finally:
        os.remove(script_path)
        os.remove(data_path)

    assert result is not None, "no result"
    assert result != "", "empty result"


@with_setup(setup, teardown)
def test_movies():
    script_path = "hope/domain/rt_movies.mcr"
    data_path = "tests/integration/data/pdb/62e34ee12ab3988ac92eed42.pdb"

    fig_name = 'test_'

    result = yasara_script.run(script_path, data_path, f"fig=\'{fig_name}\' " +
                                                       'resnum=\'151\' ' +
                                                       'target=\'THR\' ' +
                                                       'chain=\'A\' ' +
                                                       'inscode=\'\'')

    assert result is not None, "no result"
    assert result != [], "empty result"

    file_names = [os.path.basename(path) for path in result]

    assert f"{fig_name}turning.gif" in file_names
    assert f"{fig_name}morphing.gif" in file_names
