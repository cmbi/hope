import logging

from flask import Blueprint, render_template

_log = logging.getLogger(__name__)

bp = Blueprint('dashboard', __name__)


@bp.route("/", methods=['GET', 'POST'])
def index():
    return render_template("dashboard/index.html")


@bp.route("/report/<celery_id>", methods=['GET'])
def report(celery_id):
    return render_template("dashboard/report.html", celery_id=celery_id)


@bp.errorhandler(Exception)
def exception_error_handler(error):  # pragma: no cover
    _log.error("Unhandled exception: {}".format(error))
    return render_template('dashboard/error.html', msg=error), 500
