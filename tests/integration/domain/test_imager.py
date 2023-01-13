import os
from tempfile import mkdtemp
from shutil import rmtree
from io import StringIO

from nose.tools import eq_, ok_, with_setup
from Bio.PDB.PDBParser import PDBParser

from hope.settings import (WHATIF_URL, YASARA_URL, YASARA_OUTPUT_DIR,
                           EMBOSSNEEDLE_URL, HOMMOD_URL)
from hope.domain import aligner
from hope.domain import imager, modeler
from hope.services.helpers.cache import cache_manager as cm
from hope.services.yasara import yasara_script
from hope.services.whatif import whatif
from hope.services.hommod import modeling_service
from hope.services.ebi import emboss_needle
from hope.domain.sequence.providers.pdb import PdbSequenceProvider
from hope.controllers.structure import reports_problem_structure
from hope.services.types import ServiceError


def setup():
    emboss_needle.url = EMBOSSNEEDLE_URL
    whatif.url = WHATIF_URL
    yasara_script.url = YASARA_URL
    yasara_script.output_dir = mkdtemp()
    modeling_service.url = HOMMOD_URL
    modeling_service.output_dir = mkdtemp()

    cm.disable()


def teardown():
    cm.enable()

    if os.path.isdir(modeling_service.output_dir):
        rmtree(modeling_service.output_dir)

    if os.path.isdir(yasara_script.output_dir):
        rmtree(yasara_script.output_dir)


@with_setup(setup, teardown)
def test_create_stills():
    pdb_content = whatif.call('DownloadPDB', '1crn')
    image_files = imager.create_stills(pdb_content, 'A', 30, 'Pro')
    eq_(len(image_files), 5)
    for image_file in image_files:
        ok_(os.path.exists(image_file))
        os.remove(image_file)


@with_setup(setup, teardown)
def test_create_movies():
    pdb_content = whatif.call('DownloadPDB', '1crn')
    movie_files = imager.create_movies(pdb_content, 'A', 30, 'Pro')
    eq_(len(movie_files), 2)
    for movie_file in movie_files:
        ok_(os.path.exists(movie_file))
        os.remove(movie_file)


@with_setup(setup, teardown)
def test_create_movies_model():
    with open("tests/integration/data/pdb/62e34ee12ab3988ac92eed42.pdb", 'rt') as f:
        pdb_content = f.read()

    movie_files = imager.create_movies(pdb_content, 'A', 151, 'Thr')
    eq_(len(movie_files), 2)
    for movie_file in movie_files:
        ok_(os.path.exists(movie_file))
        os.remove(movie_file)


@with_setup(setup, teardown)
def test_get_yasara_pos():
    user_seq = 'MAPAADMTSLPLGVKVEDSAFGKPAGGGAGQAPSAAAATAAAMGADEEGAKPKVSPSLLP'+\
               'FSVEALMADHRKPGAKESALAPSEGVQAAGGSAQPLGVPPGSLGAPDAPSSPRPLGHFSV'+\
               'GGLLKLPEDALVKAESPEKPERTPWMQSPRFSPPPARRLSPPACTLRKHKTNRKPRTPFT'+\
               'TAQLLALERKFRQKQYLSIAERAEFSSSLSLTETQVKIWFQNRRAKAKRLQEAELEKLKM'+\
               'AAKPMLPPAAFGLSFPLGGPAAVAAAAGASLYGASGPFQRAALPVAPVGLYTAHVGYSMY'+\
               'HLT'
    pdb_seq = 'RKPRTPFTTAQLLALERKFRQKQYLSIAERAEFSSSLSLTETQVKIWFQNRRAKAKR'
    user_pos = 225
    pdb_chain, pdb_pos = aligner.get_aligned_position(user_seq, {'A': pdb_seq}, user_pos)
    pdb_content = whatif.call('DownloadPDB', '1ig7')
    chain, res_num, insertion_code = imager._get_yasara_pos(pdb_content, pdb_chain, pdb_pos)
    eq_(chain, 'A')
    eq_(res_num, 154)
    eq_(insertion_code, '')


@with_setup(setup, teardown)
def test_get_yasara_pos_5syt():
    user_seq = "MGMWASLDALWEMPAEKRIFGAVLLFSWTVYLWETFLAQRQRRIYKTTTHVPPELGQIMDSETFEKSRLYQL" + \
               "DKSTFSFWSGLYSETEGTLILLFGGIPYLWRLSGRFCGYAGFGPEYEITQSLVFLLLATLFSALTGLPWSLY" + \
               "NTFVIEEKHGFNQQTLGFFMKDAIKKFVVTQCILLPVSSLLLYIIKIGGDYFFIYAWLFTLVVSLVLVTIYA" + \
               "DYIAPLFDKFTPLPEGKLKEEIEVMAKSIDFPLTKVYVVEGSKRSSHSNAYFYGFFKNKRIVLFDTLLEEYS" + \
               "VLNKDIQEDSGMEPRNEEEGNSEEIKAKVKNKKQGCKNEEVLAVLGHELGHWKLGHTVKNIIISQMNSFLCF" + \
               "FLFAVLIGRKELFAAFGFYDSQPTLIGLLIIFQFIFSPYNEVLSFCLTVLSRRFEFQADAFAKKLGKAKDLY" + \
               "SALIKLNKDNLGFPVSDWLFSMWHYSHPPLLERLQALKTMKQH"

    pdb_content = whatif.call('DownloadPDB', '5syt')
    pdb_sequences = PdbSequenceProvider.get_sequences(pdb_content)
    user_pos = 339
    chain, pdb_pos = aligner.get_aligned_position(user_seq, pdb_sequences, user_pos)
    chain, res_num, insertion_code = imager._get_yasara_pos(pdb_content, chain, pdb_pos)

    structure = PDBParser.ParsePDB("struct", StringIO(pdb_content))

    atom = None
    res_id = str(res_num) + insertion_code
    for a in structure.get_atoms():
        if a.chain == chain and (a.parent.id[1] + a.parent.id[2]) == res_id:
            atom_record = record
            break

    ok_(atom is not None)
    eq_(atom.parent.resname, "HIS")


@with_setup(setup, teardown)
def test_get_yasara_pos_off_by_one():
    pdb_content = whatif.call('DownloadPDB', '4aq3')
    chain, res_num, insertion_code = imager._get_yasara_pos(pdb_content, 'A', 12)
    eq_(chain, 'A')
    eq_(res_num, 20)
    eq_(insertion_code, '')


def test_create_images_mmcif():
    with open("tests/integration/data/mmcif/7e7e9c2e-7afe-4d97-8a0d-2df1b5ab93ba.cif", 'r') as f:
        model_content = f.read()

    try:
        image_files = imager.create_stills(model_content, 'A', 1, 'Leu')

        eq_(len(image_files), 5)
        for image_file in image_files:
            ok_(os.path.exists(image_file))

    except ServiceError as e:
        ok_(reports_problem_structure(e))
