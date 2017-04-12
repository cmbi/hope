from hope.trottle import trottle_calls
from hope.factory import create_app, create_celery_app
from hope.default_settings import MONGODB_URI
from nose.tools import eq_, with_setup
from hope.storage import storage
from hope.services.helpers.cache import cache_manager as cm


def setup():
    flask_app = create_app({'TESTING': True,
                            'CELERY_ALWAYS_EAGER': True,
                            'DSSP_ROOT': '/dssp/',
                            'DSSP_REDO_ROOT': '/dssp_redo/',
                            'HSSP_ROOT': '/hssp/',
                            'HSSP_STO_ROOT': '/hssp3/'})
    celery_app = create_celery_app(flask_app)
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
def test_trottle():

    from celery import current_app as celery_app

    @celery_app.task
    @trottle_calls(10)
    def task(x):
        return x

    results = []
    for i in range(100):
        results.append(task.delay(1))

    for result in results:
        eq_(1, result.get())
