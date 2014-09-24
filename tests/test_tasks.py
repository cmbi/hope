from hope.factory import create_app, create_celery_app


class TestTasks(object):

    @classmethod
    def setup_class(cls):
        flask_app = create_app({'TESTING': True,
                                'CELERY_ALWAYS_EAGER': True,
                                'DSSP_ROOT': '/dssp/',
                                'DSSP_REDO_ROOT': '/dssp_redo/',
                                'HSSP_ROOT': '/hssp/',
                                'HSSP_STO_ROOT': '/hssp3/'})
        cls.celery = create_celery_app(flask_app)
