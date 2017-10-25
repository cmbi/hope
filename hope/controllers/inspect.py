from celery import Celery

from hope.application import app


def inspect(method):

    # Must do each inspect request with a fresh celery app to overcome a bug.
    celery_app = Celery(__name__,
                        backend='amqp',
                        broker=app.config['CELERY_BROKER_URL'])

    i = celery_app.control.inspect()

    return getattr(i, method)()
