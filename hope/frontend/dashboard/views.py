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
        report_id = create_report(form.sequence.data,
                                  form.position.data,
                                  form.mutation.data)
        return redirect(url_for('dashboard.progress', report_id=report_id))
    return render_template("dashboard/index.html", form=form)


@bp.route("/progress/<report_id>", methods=['GET'])
def progress(report_id):
    return render_template("dashboard/progress.html", report_id=report_id)


@bp.route("/report/<report_id>", methods=['GET'])
def report(report_id):
    return render_template("dashboard/report.html", report_id=report_id)


@bp.errorhandler(Exception)
def exception_error_handler(error):  # pragma: no cover
    _log.error("Unhandled exception: {}".format(error))
    return render_template('dashboard/error.html', msg=error), 500
