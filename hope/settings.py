import datetime

from celery.schedules import crontab
from kombu import Exchange, Queue

# Celery
default_exchange = Exchange('hope', type='direct')

CELERY_TASK_SERIALIZER = 'pickle'
CELERY_RESULT_SERIALIZER='pickle'
CELERY_ACCEPT_CONTENT = ['pickle']
CELERY_BROKER_URL = 'amqp://guest@hope_rabbitmq_1'
CELERY_DEFAULT_EXCHANGE = 'default'
CELERY_DEFAULT_QUEUE = 'hope_features'
CELERY_QUEUES = (
    Queue('hope_blast', default_exchange, routing_key='hope_blast'),
    Queue('hope_features', default_exchange, routing_key='hope_features'),
    Queue('hope_models', default_exchange, routing_key='hope_models'),
    Queue('hope_kmad', default_exchange, routing_key='hope_kmad'),
    Queue('hope_interpro', default_exchange, routing_key='hope_interpro'),
    Queue('hope_pisa', default_exchange, routing_key='hope_pisa'),
    Queue('hope_media', default_exchange, routing_key='hope_media'),
)
CELERY_RESULT_BACKEND = 'redis://hope_redis_1/0'
CELERY_TASK_RESULT_EXPIRES = datetime.timedelta(days=31)
CELERY_TRACK_STARTED = True
CELERY_IGNORE_RESULT = False
CELERYBEAT_SCHEDULE = {
    # Every day at midnight
    'remove_old_reports': {
        'task': 'hope.tasks.remove_old_reports',
        'schedule': crontab(hour=0, minute=0),
    },
    'restart_stale_reports': {
        'task': 'hope.tasks.restart_stale_reports',
        'schedule': crontab(hour=0, minute=0),
    },
}

# E-mail
NOTIFICATION_SENDER = "noreply@hope.cmbi.umcn.nl"
ADMINISTRATOR_EMAIL = "Coos.Baakman@radboudumc.nl"
BLOCKED_SUPPORT_ADDRESSES = ["syttsgfgs@gmail.com", "d.e.r.ri.c.kca.r.lo9.9.9@gmail.com",
                             "s.op.hi.e.sm.iths.e.ve.n@gmail.com",
                             "s.op.h.ie.smi.th.s.e.ve.n@gmail.com",
                             "s.o.p.hiesm.it.h.seven@gmail.com",
                             "hq7fg16@tvdetkamekfksmotr.site"]

# Cache
CACHE_REDIS_HOST = 'hope_redis_1'
CACHE_REDIS_PORT = 6379
CACHE_REDIS_DB = 1
CACHE_EXPIRATION_TIME = 60*60*24*30  # 30 days
CACHE_LOCK_TIMEOUT = 5  # 5 seconds

# Database
MONGODB_URI = 'mongodb://hope_mongo_1'
MONGODB_DB_NAME = 'hope'

# Service URLs
ESP_URL = 'http://evs.gs.washington.edu/evs_bulk_data/' +\
          'ESP6500SI-V2-SSA137.GRCh38-liftover.snps_indels.vcf.tar.gz'
GO_URL = 'https://www.ebi.ac.uk/ols/api'
HUMSAVAR_URL = 'ftp.uniprot.org/pub/databases/uniprot/' +\
               'current_release/knowledgebase/complete/docs/humsavar.txt'
INTERPRO_URL = 'http://www.ebi.ac.uk/Tools/services/rest/iprscan5'
KMAD_URL = 'https://www3.cmbi.umcn.nl/kmad/api'
MRS_BLAST_WSDL_URL = 'https://mrs.cmbi.umcn.nl/mrsws/blast/wsdl'
MRS_BLAST_ENDPOINT_URL = 'https://mrs.cmbi.umcn.nl/mrsws/blast'
MRS_SEARCH_WSDL_URL = 'https://mrs.cmbi.umcn.nl/mrsws/search/wsdl'
MRS_SEARCH_ENDPOINT_URL = 'https://mrs.cmbi.umcn.nl/mrsws/search'
PISA_URL = 'http://www.ebi.ac.uk/pdbe/pisa/cgi-bin'
REPROF_URL = 'http://cmbi23.cmbi.umcn.nl:8014/api'
UNIPROT_URL = 'https://www.uniprot.org'
WHATIF_URL = 'http://chelonium.cmbi.umcn.nl:8087'
XSSP_URL = 'https://www3.cmbi.umcn.nl/xssp/api'
YASARA_URL = 'http://chelonium.cmbi.umcn.nl:7000/api'
HOMMOD_URL = 'http://chelonium.cmbi.umcn.nl:7001/api'
EMBOSSWATER_URL = 'http://www.ebi.ac.uk/Tools/services/rest/emboss_water'
EMBOSSNEEDLE_URL = 'http://www.ebi.ac.uk/Tools/services/rest/emboss_needle'
HOPE_URL = 'http://www.cmbi.umcn.nl/hope'

# Files
#GO_PARENTS_FILE = 'hope/domains/go_terms/providers/interestingGoParents.txt'

# Service Paths
YASARA_OUTPUT_DIR = '/var/local/hope/yasara'
HOMMOD_OUTPUT_DIR = '/var/local/hope/hommod'
ESP_OUTPUT_DIR = '/var/local/hope/esp'
UNIPROT_OUTPUT_DIR = '/var/local/hope/uniprot'

# Timeouts and Intervals (seconds)
KMAD_JOB_TIMEOUT = 86400  # one day
KMAD_HTTP_TIMEOUT = 90
KMAD_POLL_INTERVAL = 10
EMBOSS_NEEDLE_JOB_TIMEOUT = 1200
EMBOSS_NEEDLE_HTTP_TIMEOUT = 90
EMBOSS_NEEDLE_POLL_INTERVAL = 10
EMBOSS_WATER_JOB_TIMEOUT = 600
EMBOSS_WATER_HTTP_TIMEOUT = 90
EMBOSS_WATER_POLL_INTERVAL = 10
GO_HTTP_TIMEOUT = 90
WHATIF_SOAP_TIMEOUT = 43200  # twelve hours
MRS_BLAST_JOB_TIMEOUT = 10800  # three hours
MRS_BLAST_SOAP_TIMEOUT = 90
MRS_BLAST_POLL_INTERVAL = 10
MRS_SEARCH_SOAP_TIMEOUT = 90
HOMMOD_HTTP_TIMEOUT = 90
HOMMOD_POLL_INTERVAL = 10
XSSP_HTTP_TIMEOUT = 90
XSSP_POLL_INTERVAL = 10
XSSP_JOB_TIMEOUT = 86400  # one day
INTERPRO_JOB_TIMEOUT = 7200
INTERPRO_HTTP_TIMEOUT = 90
INTERPRO_POLL_INTERVAL = 10

# Http Connections
REQUEST_RETRIES = 5
REQUEST_INTERVAL = 1.0  # seconds
