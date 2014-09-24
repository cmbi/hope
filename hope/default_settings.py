from kombu import Exchange, Queue

# Celery
CELERY_BROKER_URL = 'amqp://guest@localhost'
CELERY_DEFAULT_QUEUE = 'hope'
CELERY_QUEUES = (
    Queue('hope', Exchange('hope'), routing_key='hope'),
)
CELERY_RESULT_BACKEND = 'redis://localhost/1'
