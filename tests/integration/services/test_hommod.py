import os

from nose.tools import eq_, ok_, with_setup

from hope.default_settings import MONGODB_URI, HOMMOD_OUTPUT_DIR
from hope.factory import create_app, create_celery_app
from hope.services.helpers.cache import cache_manager as cm
from hope.services.hommod import modeling_service
from hope.storage import storage


def setup():
    flask_app = create_app({'TESTING': True,
                            'CELERY_ALWAYS_EAGER': True,
                            'DSSP_ROOT': '/dssp/',
                            'DSSP_REDO_ROOT': '/dssp_redo/',
                            'HSSP_ROOT': '/hssp/',
                            'HSSP_STO_ROOT': '/hssp3/'})
    create_celery_app(flask_app)
    storage.db_name = 'test'
    storage.uri = MONGODB_URI
    storage.connect()
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()
    storage.remove('reports', {})
    storage.remove('sequences', {})
    storage.remove('features', {})


@with_setup(setup, teardown)
def test_run():
    sequence = "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN"
    result = modeling_service.run(sequence, 10, 'HUMAN')

    eq_(os.path.dirname(result['file_path']), HOMMOD_OUTPUT_DIR)
    ok_(os.path.exists(result['file_path']))


@with_setup(setup, teardown)
def test_run_with_template():
    sequence = "TTCCPSIVARSNFNVCRLPGTPEAICATYTGCIIIPGATCPGDYAN"
    result = modeling_service.run(sequence, 10, 'HUMAN', '1EJG_A')

    eq_(result['metadata']['template'], '1ejg_A')
    ok_('1ejg_A' in result['metadata']['alignment'])
    eq_(result['metadata']['alignment']['1ejg_A'],
        'TTCCPSIVARSNFNVCRLPGTPEALCATYTGCIIIPGATCPGDYAN')
