import os

from hope.storage import storage


def before_all(context):
    os.environ["HOPE_SETTINGS"] = '../behave_settings.py'
    from hope.application import app, celery

    app.config.update({'TESTING': True,
                       'DSSP_ROOT': '/dssp/',
                       'DSSP_REDO_ROOT': '/dssp_re',
                       'HSSP_ROOT': '/hssp/',
                       'HSSP_STO_ROOT': '/hssp3/'})

    # XXX: Workaround: CELERY_ALWAYS_EAGER should be set to True so a running
    #      instance of celery isn't required; however, this produces the error:
    #
    #          run() got multiple values for keyword argument 'header'
    #
    #      Mocking cannot be used in the behave tests until this has been fixed
    #      because celery has to be run as a separate process.
    #
    #      See: https://github.com/celery/celery/issues/2546
    celery.conf.update({'TESTING': True, 'CELERY_ALWAYS_EAGER': False})

    context.flask_app = app
    context.celery_app = celery
    context.app = context.flask_app.test_client()

    storage.db_name = app.config['MONGODB_DB_NAME']
    storage.uri = app.config['MONGODB_URI']
    storage.connect()

    # Disable cache
    from hope.services.helpers.cache import cache_manager as cm
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })
