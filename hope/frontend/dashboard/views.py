import logging

from flask import Blueprint, redirect, render_template, url_for

from hope.domain.report import create_report
from hope.frontend.dashboard.forms import InputForm


_log = logging.getLogger(__name__)

bp = Blueprint('dashboard', __name__)


@bp.route("/", methods=['GET', 'POST'])
def index():
    form = InputForm()
    if form.validate_on_submit():
        celery_id = create_report(form.sequence.data,
                                  form.position.data,
                                  form.mutation.data)
        return redirect(url_for('dashboard.progress', celery_id=celery_id))
    return render_template("dashboard/index.html", form=form)


@bp.route("/progress/<celery_id>", methods=['GET'])
def progress(celery_id):
    return render_template("dashboard/progress.html", celery_id=celery_id)


@bp.route("/report/<celery_id>", methods=['GET'])
def report(celery_id):
    return render_template("dashboard/report.html", celery_id=celery_id)


@bp.errorhandler(Exception)
def exception_error_handler(error):  # pragma: no cover
    _log.error("Unhandled exception: {}".format(error))
    return render_template('dashboard/error.html', msg=error), 500
