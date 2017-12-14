from nose.tools import with_setup, ok_

from hope.services.yasara import yasara_script
from hope.domain import imager
from hope.controllers.structure import reports_problem_structure
from hope.services.whatif import pdb_downloader
from hope.settings import WHATIF_URL, YASARA_URL, YASARA_OUTPUT_DIR
from hope.services.types import ServiceError


def setup():
    pdb_downloader.url = WHATIF_URL
    yasara_script.url = YASARA_URL
    yasara_script.output_dir = YASARA_OUTPUT_DIR

def end():
    pass

@with_setup(setup, end)
def test_3nte():

    pdb_content = pdb_downloader.download('3nte')

    try:
        image_files = imager.create_movies(pdb_content, 30, 'ARG')
    except ServiceError as e:
        ok_(reports_problem_structure(e))
