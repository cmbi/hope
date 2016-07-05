import logging
from logging.handlers import SMTPHandler

from celery import Celery
from flask import Flask
import hope

_log = logging.getLogger(__name__)
sh = logging.StreamHandler()

def create_app(settings=None):
    _log.info("Creating app")

    app = Flask(__name__, static_folder='frontend/static',
                template_folder='frontend/templates')
    app.config.from_object('hope.default_settings')
    if settings:
        app.config.update(settings)
    else:  # pragma: no cover
        app.config.from_envvar('HOPE_SETTINGS')  # pragma: no cover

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
        mail_handler = SMTPHandler((app.config["MAIL_SERVER"],
                                   app.config["MAIL_SMTP_PORT"]),
                                   app.config["MAIL_FROM"],
                                   app.config["MAIL_TO"],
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

    # Use ProxyFix to correct URL's when redirecting.
    from hope.middleware import ReverseProxied
    app.wsgi_app = ReverseProxied(app.wsgi_app)

    # Initialise extensions
    from hope import mail, toolbar
    toolbar.init_app(app)
    mail.init_app(app)

    # Initialise services
    from hope.services.esp import esp
    from hope.services.ebi import emboss_needle, emboss_water, go
    from hope.services.helpers.cache import cache_manager as cm
    from hope.services.interpro import interpro
    from hope.services.kmad import kmad
    from hope.services.mrs import mrs_blast, mrs_search
    from hope.services.pisa import pisa
    from hope.services.reprof import reprof
    from hope.services.uniprot import humsavar, uniprot
    from hope.services.whatif import whatif
    from hope.services.xssp import xssp
    from hope.services.yasara import yasara_script
    from hope.services.hommod import modeling_service
    cm.load_config(app.config['CACHE_CONFIG'])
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
    mrs_blast.url = app.config['MRS_BLAST_URL']
    mrs_search.url = app.config['MRS_SEARCH_URL']
    pisa.url = app.config['PISA_URL']
    reprof.url = app.config['REPROF_URL']
    uniprot.url = app.config['UNIPROT_URL']
    whatif.url = app.config['WHATIF_URL']
    xssp.url = app.config['XSSP_URL']
    yasara_script.output_dir = app.config['YASARA_OUTPUT_DIR']
    yasara_script.url = app.config['YASARA_URL']

    # Database
    from hope.storage import storage
    storage.uri = app.config['MONGODB_URI']
    storage.db_name = app.config['MONGODB_DB_NAME']
    storage.connect()

    # Register jinja2 filters
    from hope.frontend.filters import beautify_docstring
    app.jinja_env.filters['beautify_docstring'] = beautify_docstring

    # Register function to be used from templates
    from hope.frontend.functions import (get_features, blosum62,
                                         residue_by_profile,
                                         residue_by_blosum62,
                                         is_charge_positive,
                                         is_charge_negative,
                                         is_charge_neutral)
    app.jinja_env.globals['get_features'] = get_features
    app.jinja_env.globals['blosum62'] = blosum62
    app.jinja_env.globals['residue_by_profile'] = residue_by_profile
    app.jinja_env.globals['residue_by_blosum62'] = residue_by_blosum62
    app.jinja_env.globals['is_charge_positive'] = is_charge_positive
    app.jinja_env.globals['is_charge_negative'] = is_charge_negative
    app.jinja_env.globals['is_charge_neutral'] = is_charge_neutral
    app.jinja_env.globals['HOPE_VERSION'] = hope.version

    # Backported from jinja 2.8.
    app.jinja_env.tests['equalto'] = lambda value, other: value == other
    app.jinja_env.tests['lt'] = lambda value, other: value < other
    app.jinja_env.tests['lte'] = lambda value, other: value <= other
    app.jinja_env.tests['gt'] = lambda value, other: value > other
    app.jinja_env.tests['gte'] = lambda value, other: value >= other
    app.jinja_env.tests['in'] = lambda value, other: value in other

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
                    backend='amqp',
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
