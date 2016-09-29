import logging

from flask import (abort, Blueprint, current_app, redirect, render_template,
                   request, send_from_directory, url_for)
from bson.errors import InvalidId
from bson.objectid import ObjectId

from hope.storage import storage
from hope.domain.method import (calc_percentage_identity,
                                calc_required_modeling_percentage)
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
from hope.controllers.report import create_report, recreate_report, get_status
from hope.frontend.report.models import Report as FrontendReport
from hope.frontend.dashboard.forms import InputForm

from hope.models.job import JobFactory
from hope.report import Report, ReportGenerator


_log = logging.getLogger(__name__)

bp = Blueprint('report', __name__)


class ReportGoneError(Exception):
    pass


class InvalidReportIdError(Exception):
    pass


@bp.route("/input/", methods=['GET', 'POST'])
def input():
    form = InputForm()
    if form.validate_on_submit():
        report_id = create_report(form.sequence.data, form.position.data,
                                  form.mutation.data)

        return redirect(url_for('report.progress', report_id=report_id))
    return render_template("report/input.html", form=form)


@bp.route("/progress/<report_id>/", methods=['GET'])
def progress(report_id):
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    if report is None:
        _log.info("Report not found: {}".format(report_id))
        raise ReportGoneError()
    return render_template("report/progress.html", report_id=report_id)


@bp.route("/retry/<report_id>/", methods=['GET'])
def retry(report_id):
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    if report is None:
        _log.info("Report not found: {}".format(report_id))
        raise ReportGoneError()

    recreate_report(report)
    return redirect(url_for('report.progress', report_id=report_id))


@bp.route("/report/<report_id>/", methods=['GET'])
def report(report_id):
    try:
        raw_report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    except InvalidId:
        raise InvalidReportIdError()

    if raw_report is None:
        _log.info("Report not found: {}".format(report_id))
        raise ReportGoneError()

    # If the report failed, redirect to the progress page.
    statuses = get_status(raw_report)
    status_values = [ts['status'] for ts in statuses]
    if any([s == "FAILURE" for s in status_values]):
        _log.info("Report failed, redirecting to progress page.")
        return redirect(url_for('report.progress', report_id=report_id))

    # If the report is still running, redirect to the progress page.
    if any([s == "PENDING" or s == "STARTED" for s in status_values]):
        _log.info("Report still running, redirecting to progress page.")
        return redirect(url_for('report.progress', report_id=report_id))

    sequence = storage.find_one('sequences', {'report_id': ObjectId(report_id),
                                              'source': 'user'})
    assert sequence is not None

    pct_identity = calc_percentage_identity(raw_report['best_blast_pdb'])
    required_pct_identity = calc_required_modeling_percentage(
        raw_report['best_blast_pdb'])

    method_data = {
        'best_blast_pdb': raw_report['best_blast_pdb'],
        'best_blast_su': raw_report['best_blast_su'],
        'pdb_pct_identity': pct_identity,
        'pdb_required_pct_identity': required_pct_identity
    }

    report = FrontendReport(report_id)
    job = JobFactory.make_job(report, method_data, raw_report['sequence'],
                              raw_report['position'], raw_report['mutant'])

    report_generator = ReportGenerator()
    report_html = report_generator.generate_report(job, Report.Type.HTML)

    return render_template("report/output.html", output=report_html)


@bp.route('/get_sequence/')
def get_sequence():
    """
    Gets the sequence for the given pdb_id or uniprot_id, passed as a form
    argument.

    Unknown amino acids are removed from the sequence before it's returned.
    """

    pdb_id = request.args.get('pdb_id', None)
    uniprot_id = request.args.get('uniprot_id', None)

    if pdb_id:
        sequence = WhatifSequenceProvider.get_sequence(pdb_id)
    elif uniprot_id:
        sequence = UniprotSequenceProvider.get_sequence(uniprot_id)
    else:
        abort(400)

    sequence = filter(lambda r: r != 'X', sequence)

    return sequence


@bp.route('/yasara/<path:filename>/')
def yasara_file(filename):
    return send_from_directory(current_app.config['YASARA_OUTPUT_DIR'],
                               filename)


@bp.errorhandler(ReportGoneError)
def report_gone(error):
    return render_template('report/gone.html', msg=error), 410


@bp.errorhandler(InvalidReportIdError)
def report_invalid_id(error):
    return render_template('report/invalid_id.html', msg=error), 400


@bp.errorhandler(Exception)
def exception_error_handler(error):  # pragma: no cover
    import traceback
    _log.error("Unhandled exception:\n{}".format(traceback.format_exc(error)))
    return render_template('error.html', msg=error), 500
