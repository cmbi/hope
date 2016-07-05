# Flask
DEBUG = True
SECRET_KEY = 'development_key'

# Email logging settings
MAIL_SERVER = "131.174.165.22"
MAIL_SMTP_PORT = 25
MAIL_FROM = "hope@cmbi.umcn.nl"
MAIL_TO = ["Jon.Black@radboudumc.nl"]

# Flask-Mail settings
# The MAIL_SERVER setting above is also used.
MAIL_DEFAULT_SENDER = MAIL_FROM
