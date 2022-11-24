import logging
from logging.handlers import RotatingFileHandler, SMTPHandler

from celery import Celery
from flask import Flask

import hope
import os

from hope.controllers.report import report_showable

_log = logging.getLogger(__name__)
sh = logging.StreamHandler()
file_handler = RotatingFileHandler(os.environ["LOG_FILENAME"], maxBytes=10485760)


def create_app(settings=None):
    _log.info("Creating app")

    app = Flask(__name__, static_folder='frontend/static',
                template_folder='frontend/templates')
    app.config.from_object('hope.settings')
    if settings:
        app.config.update(settings)

    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]

    # Set the jinja extensions
    app.jinja_options = {
        'extensions': ['jinja2.ext.autoescape',
                       'jinja2.ext.with_',
                       'jinja2.ext.do']
    }

    # Set the maximum content length to 150MB. This is to allow large PDB files
    # to be sent in post requests. The largest PDB file found to date is 109MB
    # in size.
    app.config['MAX_CONTENT_LENGTH'] = 1024 * 1024 * 150

    # Ignore Flask's built-in logging
    # app.logger is accessed here so Flask tries to create it
    app.logger_name = "nowhere"
    app.logger

    # Configure email logging. It is somewhat dubious to get _log from the
    # root package, but I can't see a better way. Having the email handler
    # configured at the root means all child loggers inherit it.
    hope_logger = logging.getLogger('hope')

    # Only log to email during production.
    if not app.debug and not app.testing:  # pragma: no cover
        mail_handler = SMTPHandler((os.environ["MAIL_SERVER"],
                                   os.environ["MAIL_SMTP_PORT"]),
                                   os.environ["MAIL_FROM"],
                                   os.environ["MAIL_TO"].split(','),
                                   "hope failed")
        mail_handler.setLevel(logging.ERROR)
        hope_logger.addHandler(mail_handler)
        mail_handler.setFormatter(
            logging.Formatter("Message type: %(levelname)s\n" +
                              "Location: %(pathname)s:%(lineno)d\n" +
                              "Module: %(module)s\n" +
                              "Function: %(funcName)s\n" +
                              "Time: %(asctime)s\n" +
                              "Message:\n" +
                              "%(message)s"))

    # Only log to the console during development and production, but not during
    # testing.
    if app.testing:
        hope_logger.setLevel(logging.DEBUG)
    else:
        # This is the formatter used for the Flask app.
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        sh.setFormatter(formatter)
        hope_logger.addHandler(sh)

        if app.debug:
            hope_logger.setLevel(logging.DEBUG)
        else:
            hope_logger.setLevel(logging.INFO)

            # Log to file in production as well.  Log filename is loaded from
            # the environment, not from the settings file. maxBytes = 10MB.
            file_handler.setLevel(logging.INFO)
            file_handler.setFormatter(formatter)
            hope_logger.addHandler(file_handler)

    # Use ProxyFix to correct URL's when redirecting.
    from hope.middleware import ReverseProxied
    app.wsgi_app = ReverseProxied(app.wsgi_app)

    # Initialise services
    from hope.services.esp import esp
    from hope.services.ebi import emboss_needle, emboss_water, go
    from hope.services.helpers.cache import cache_manager as cm
    from hope.services.helpers.retry import request_retrier
    from hope.services.interpro import interpro
    from hope.services.kmad import kmad
    from hope.services.mrs import mrs_blast, mrs_search
    from hope.services.pisa import pisa
    from hope.services.reprof import reprof
    from hope.services.uniprot import humsavar, uniprot
    from hope.services.rcsb import rcsb
    from hope.services.whatif import whatif, pdb_downloader
    from hope.services.xssp import xssp
    from hope.services.yasara import yasara_script
    from hope.services.hommod import modeling_service
    from hope.services.mail import mail
    from hope.services.vep import vep
    cm.redis_hostname = app.config['CACHE_REDIS_HOST']
    cm.redis_port = app.config['CACHE_REDIS_PORT']
    cm.redis_db = app.config['CACHE_REDIS_DB']
    cm.expiration_time = app.config['CACHE_EXPIRATION_TIME']
    cm.lock_timeout = app.config['CACHE_LOCK_TIMEOUT']
    request_retrier.interval = app.config['REQUEST_INTERVAL']
    request_retrier.retries = app.config['REQUEST_RETRIES']
    emboss_needle.url = app.config['EMBOSSNEEDLE_URL']
    emboss_water.url = app.config['EMBOSSWATER_URL']
    esp.output_dir = app.config['ESP_OUTPUT_DIR']
    esp.url = app.config['ESP_URL']
    go.url = app.config['GO_URL']
    humsavar.output_dir = app.config['UNIPROT_OUTPUT_DIR']
    humsavar.url = app.config['HUMSAVAR_URL']
    interpro.url = app.config['INTERPRO_URL']
    kmad.url = app.config['KMAD_URL']
    modeling_service.output_dir = app.config['HOMMOD_OUTPUT_DIR']
    modeling_service.url = app.config['HOMMOD_URL']
    mrs_blast.wsdl_url = app.config['MRS_BLAST_WSDL_URL']
    mrs_blast.endpoint_url = app.config['MRS_BLAST_ENDPOINT_URL']
    mrs_search.wsdl_url = app.config['MRS_SEARCH_WSDL_URL']
    mrs_search.endpoint_url = app.config['MRS_SEARCH_ENDPOINT_URL']
    pisa.url = app.config['PISA_URL']
    reprof.url = app.config['REPROF_URL']
    whatif.url = app.config['WHATIF_URL']
    pdb_downloader.url = app.config['WHATIF_URL']
    xssp.url = app.config['XSSP_URL']
    yasara_script.output_dir = app.config['YASARA_OUTPUT_DIR']
    yasara_script.url = app.config['YASARA_URL']
    mail.smtp_hostname = os.environ["MAIL_SERVER"]
    vep.uri = app.config["VEP_URI"]
    vep.timeout = app.config["VEP_TIMEOUT"]

    # Databases
    from hope.storage import storage
    storage.uri = app.config['MONGODB_URI']
    storage.db_name = app.config['MONGODB_DB_NAME']
    storage.connect()

    from hope.services.dbnsfp import dbnsfp
    dbnsfp.uri = app.config['MONGODB_URI']
    dbnsfp.db_name = app.config['DBNSFP_DB_NAME']

    # Register jinja2 filters
    from hope.frontend.filters import (beautify_docstring, set_q_value)
    app.jinja_env.filters['beautify_docstring'] = beautify_docstring
    app.jinja_env.filters['set_q_value'] = set_q_value
    app.jinja_env.globals['HOPE_VERSION'] = hope.version

    # Backported from jinja 2.8.
    app.jinja_env.tests['equalto'] = lambda value, other: value == other
    app.jinja_env.tests['lt'] = lambda value, other: value < other
    app.jinja_env.tests['lte'] = lambda value, other: value <= other
    app.jinja_env.tests['gt'] = lambda value, other: value > other
    app.jinja_env.tests['gte'] = lambda value, other: value >= other
    app.jinja_env.tests['in'] = lambda value, other: value in other

    # Helper functions
    app.jinja_env.globals['report_showable'] = report_showable

    # Register blueprints
    from hope.frontend.admin.views import bp as admin_bp
    from hope.frontend.api.endpoints import bp as api_bp
    from hope.frontend.dashboard.views import bp as dashboard_bp
    from hope.frontend.report.views import bp as report_bp
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(report_bp)

    return app


def create_celery_app(app):  # pragma: no cover
    _log.info("Creating celery app")

    app = app or create_app()

    celery = Celery(__name__,
                    backend=app.config['CELERY_RESULT_BACKEND'],
                    broker=app.config['CELERY_BROKER_URL'])
    celery.conf.update(app.config)
    TaskBase = celery.Task

    class ContextTask(TaskBase):
        abstract = True

        def __call__(self, *args, **kwargs):
            with app.app_context():
                return TaskBase.__call__(self, *args, **kwargs)
    celery.Task = ContextTask

    import hope.tasks

    return celery
