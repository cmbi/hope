# Flask
DEBUG = False
SECRET_KEY = 'testing_key'

# Debug toolbar
DEBUG_TB_ENABLED = DEBUG
DEBUG_TB_INTERCEPT_REDIRECTS = False
DEBUG_TB_PROFILER_ENABLED = False

# Email logging settings
MAIL_SERVER = "131.174.165.22"
MAIL_SMTP_PORT = 25
MAIL_FROM = "hope@cmbi.umcn.nl"
MAIL_TO = ["Jon.Black@radboudumc.nl"]

# Cache (dogpile)
CACHE_CONFIG = {
    'redis': {'redis.backend': 'dogpile.cache.null'}
}

# Database
MONGODB_URI = 'mongodb://localhost'
MONGODB_DB_NAME = 'test'
