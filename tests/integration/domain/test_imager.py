import os

from nose.tools import eq_, ok_, with_setup

from hope.settings import (WHATIF_URL, YASARA_URL, YASARA_OUTPUT_DIR,
                           EMBOSSNEEDLE_URL)
from hope.domain import aligner
from hope.domain import imager
from hope.services.helpers.cache import cache_manager as cm
from hope.services.yasara import yasara_script
from hope.services.whatif import whatif
from hope.services.ebi import emboss_needle
from hope.domain.sequence.providers.pdb import PdbSequenceProvider
from hope.domain.pdb import parse_atom_records


def setup():
    emboss_needle.url = EMBOSSNEEDLE_URL
    whatif.url = WHATIF_URL
    yasara_script.url = YASARA_URL
    yasara_script.output_dir = YASARA_OUTPUT_DIR

    cm.disable()


def teardown():
    cm.enable()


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
def test_get_yasara_pos():
    user_seq = 'MAPAADMTSLPLGVKVEDSAFGKPAGGGAGQAPSAAAATAAAMGADEEGAKPKVSPSLLP'+\
               'FSVEALMADHRKPGAKESALAPSEGVQAAGGSAQPLGVPPGSLGAPDAPSSPRPLGHFSV'+\
               'GGLLKLPEDALVKAESPEKPERTPWMQSPRFSPPPARRLSPPACTLRKHKTNRKPRTPFT'+\
               'TAQLLALERKFRQKQYLSIAERAEFSSSLSLTETQVKIWFQNRRAKAKRLQEAELEKLKM'+\
               'AAKPMLPPAAFGLSFPLGGPAAVAAAAGASLYGASGPFQRAALPVAPVGLYTAHVGYSMY'+\
               'HLT'
    pdb_seq = 'CACTAATTGAAGGTCCTTCAATTAGTGACRKPRTPFTTAQLLALERKFRQKQYLS'+ \
              'IAERAEFSSSLSLTETQVKIWFQNRRAKAKRLOOOOOOOOOOOOOOOOOOOOOOO'+ \
              'OOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO'+ \
              'OOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO'+ \
              'OOOOOOOOOOOOOOOOOOOO'
    user_pos = 225
    pdb_pos = aligner.get_aligned_position(user_seq, {'A': pdb_seq}, user_pos)
    pdb_content = whatif.call('DownloadPDB', '1ig7')
    chain, res_num, insertion_code = imager._get_yasara_pos(pdb_content, 'A', pdb_pos)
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

    atom_records = parse_atom_records(pdb_content)
    atom_record = None
    res_id = str(res_num) + insertion_code
    for record in atom_records:
        if record['chain'] == chain and record['res_id'] == res_id:
            atom_record = record
            break

    ok_(atom_record is not None)
    eq_(atom_record['res_name'], "HIS")


@with_setup(setup, teardown)
def test_get_yasara_pos_off_by_one():
    pdb_content = whatif.call('DownloadPDB', '4aq3')
    chain, res_num, insertion_code = imager._get_yasara_pos(pdb_content, 'A', 12)
    eq_(chain, 'A')
    eq_(res_num, 20)
    eq_(insertion_code, '')
