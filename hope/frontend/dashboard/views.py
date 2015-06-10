import logging

from flask import Blueprint, render_template


_log = logging.getLogger(__name__)

bp = Blueprint('dashboard', __name__)


@bp.route('/', methods=['GET'])
def index():
    return render_template('dashboard/index.html')


@bp.route('/about', methods=['GET'])
def about():
    return render_template('dashboard/about.html')


@bp.route('/method', methods=['GET'])
def method():
    return render_template('dashboard/method.html')


@bp.errorhandler(Exception)
def exception_error_handler(error):  # pragma: no cover
    import traceback
    _log.error("Unhandled exception:\n{}".format(traceback.format_exc(error)))
    return render_template('error.html', msg=error), 500
