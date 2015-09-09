# Flask
DEBUG = True
SECRET_KEY = 'development_key'

# Debug toolbar
DEBUG_TB_ENABLED = DEBUG
DEBUG_TB_INTERCEPT_REDIRECTS = False
DEBUG_TB_PROFILER_ENABLED = True

# Email logging settings
MAIL_SERVER = "131.174.165.22"
MAIL_SMTP_PORT = 25
MAIL_FROM = "hope@cmbi.umcn.nl"
MAIL_TO = ["Jon.Black@radboudumc.nl"]

# Flask-Mail settings
# The MAIL_SERVER setting above is also used.
MAIL_DEFAULT_SENDER = MAIL_FROM

# Database
MONGODB_URI = 'mongodb://localhost'
MONGODB_DB_NAME = 'test'

# Services
HOMMOD_URL = 'http://bamboo.umcn.nl:8010/hommod/api' # Uses a reverse ssh tunnel
YASARA_URL = 'http://bamboo.umcn.nl:8013/yascript/api' # Uses a reverse ssh tunnel
