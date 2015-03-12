import os

from hope.default_settings import MONGODB_DB_NAME, MONGODB_URI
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
    #      I guess the error is in celery, but haven't done enough research to
    #      check.
    celery.conf.update({'TESTING': True, 'CELERY_ALWAYS_EAGER': False})

    context.flask_app = app
    context.celery_app = celery
    context.app = context.flask_app.test_client()

    storage.db_name = MONGODB_DB_NAME
    storage.uri = MONGODB_URI
    storage.connect()


def after_feature(context, feature):
    storage.remove('reports', {})
    storage.remove('sequences', {})
    storage.remove('features', {})
