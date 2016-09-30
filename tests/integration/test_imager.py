import os

from nose.tools import eq_, ok_, with_setup

from hope.default_settings import (WHATIF_URL, YASARA_URL, YASARA_OUTPUT_DIR,
                                   EMBOSSNEEDLE_URL)
from hope.domain import aligner
from hope.domain import imager
from hope.services.helpers.cache import cache_manager as cm
from hope.services.yasara import yasara_script
from hope.services.whatif import whatif
from hope.services.ebi import emboss_needle


def setup():
    emboss_needle.url = EMBOSSNEEDLE_URL
    whatif.url = WHATIF_URL
    yasara_script.url = YASARA_URL
    yasara_script.output_dir = YASARA_OUTPUT_DIR

    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@with_setup(setup, teardown)
def test_create_stills():
    pdb_content = whatif.call('DownloadPDB', '1crn')
    image_files = imager.create_stills(pdb_content, 30, 'Pro')
    eq_(len(image_files), 5)
    for image_file in image_files:
        ok_(os.path.exists(image_file))
        os.remove(image_file)


@with_setup(setup, teardown)
def test_create_movies():
    pdb_content = whatif.call('DownloadPDB', '1crn')
    movie_files = imager.create_movies(pdb_content, 30, 'Pro')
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
    pdb_pos = aligner.get_aligned_position(user_seq, pdb_seq, user_pos)
    pdb_content = whatif.call('DownloadPDB', '1ig7')
    chain, res_num, insertion_code = imager._get_yasara_pos(pdb_content, pdb_pos)
    eq_(chain, 'A')
    eq_(res_num, 154)
    eq_(insertion_code, '')

@with_setup(setup, teardown)
def test_get_yasara_pos_off_by_one():
    pdb_content = whatif.call('DownloadPDB', '4aq3')
    chain, res_num, insertion_code = imager._get_yasara_pos(pdb_content, 12)
    eq_(chain, 'A')
    eq_(res_num, 19)
    eq_(insertion_code, '')
