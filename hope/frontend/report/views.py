import logging
import sys
import traceback

from flask import (abort, Blueprint, current_app, redirect, render_template,
                   request, send_from_directory, url_for, make_response)
from bson.errors import InvalidId
from bson.objectid import ObjectId

from hope.storage import storage
from hope.domain.method import (calc_percentage_identity,
                                calc_required_modeling_percentage,
                                has_usable_backbone)
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
from hope.controllers.report import (create_report, recreate_report,
                                     get_status, report_showable)
from hope.frontend.report.models import Report as FrontendReport
from hope.frontend.dashboard.forms import InputForm

from hope.models.job import JobFactory
from hope.report import Report, ReportGenerator
from werkzeug.exceptions import NotFound, BadRequest


_log = logging.getLogger(__name__)

bp = Blueprint('report', __name__)


class ReportGoneError(Exception):
    pass


class InvalidReportIdError(Exception):
    pass


class NoModelError(Exception):
    pass


class InputError(Exception):
    pass


@bp.route("/input/", methods=['GET', 'POST'])
def input():
    form = InputForm()

    if form.validate_on_submit():
        if form.uniprot_ac.data is not None:
            sequence = UniprotSequenceProvider.get_sequence(form.uniprot_ac.data)
            form.sequence.data = ''.join([r for r in sequence if r != 'X'])
            form.pdb_ac.data = None

        elif form.pdb_ac.data is not None:
            pdb_ac = form.pdb_ac.data

            if not has_usable_backbone(pdb_ac):
                raise InputError(f"No usable backbone found in {pdb_ac}")

            sequence = WhatifSequenceProvider.get_sequence(pdb_ac)
            form.sequence.data = ''.join([r for r in sequence if r != 'X'])

        client_ip = request.remote_addr
        if 'X-Forwarded-For' in request.headers:
            client_ip = request.headers['X-Forwarded-For'].split(',')[0].strip()

        report_id = create_report(form.sequence.data, form.position.data,
                                  form.mutation.data, form.pdb_ac.data,
                                  form.uniprot_ac.data,
                                  form.modeling_method.data,
                                  client_ip)

        return redirect(url_for('report.progress', report_id=report_id))
    return render_template("report/input.html", form=form, MAX_INPUT_SEQUENCE_LENGTH=current_app.config['MAX_INPUT_SEQUENCE_LENGTH'])


@bp.route("/progress/<report_id>/", methods=['GET'])
def progress(report_id):
    try:
        report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    except InvalidId:
        raise InvalidReportIdError()

    if report is None:
        _log.info("Report not found: {}".format(report_id))
        raise ReportGoneError()
    return render_template("report/progress.html", report_id=report_id)


@bp.route("/retry/<report_id>/", methods=['GET'])
def retry(report_id):
    try:
        report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    except InvalidId:
        raise InvalidReportIdError()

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


    # If the report is failed or still running, redirect to the progress page.
    statuses = get_status(raw_report)
    if not report_showable(statuses):
        _log.info("Report still running or failed, redirecting to progress page.")
        return redirect(url_for('report.progress', report_id=report_id))

    sequence = storage.find_one('sequences', {'report_id': ObjectId(report_id),
                                              'source': 'user'})
    assert sequence is not None

    report = FrontendReport(report_id)
    job = JobFactory.make_job(
        report, raw_report['sequence'],
        raw_report['position'],
        raw_report['mutant'],
        raw_report['structure'] if 'structure' in raw_report.keys() else None,
        raw_report['model'] if 'model' in raw_report.keys() else None,
        raw_report['best_blast_su'],
        statuses
    )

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
        abort(make_response("Invalid PDB id given", 400))

    sequence = ''.join([r for r in sequence if r != 'X'])

    return sequence


@bp.route('/get_model/<report_id>/', methods=['GET'])
def get_model(report_id):
    """
    Gets the model of the given report id, if any.
    """

    try:
        report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    except InvalidId:
        raise InvalidReportIdError()

    if report is None:
        _log.info("Report not found: {}".format(report_id))
        raise ReportGoneError()

    if 'model' not in report or report['model'] is None or 'file_path' not in report['model']:
        raise NoModelError()

    with open(report['model']['file_path'], 'r') as f:
        response = make_response(f.read())

    response.headers['Content-type'] = "chemical/x-pdb"
    response.headers['Content-Disposition'] = "attachment; filename=%s.pdb" % report_id

    return response


@bp.route('/yasara/<path:filename>/')
def yasara_file(filename):
    return send_from_directory(current_app.config['YASARA_OUTPUT_DIR'],
                               filename)


@bp.route('/notify/<report_id>/', methods=['POST'])
def notify(report_id):

    email_address = request.form.get('email_address')

    _log.debug("email address submitted: {}".format(email_address))

    if email_address is None or '@' not in email_address:
        abort(make_response("Invalid e-mail addres given", 400))

    report = storage.find_one('reports', {'_id': ObjectId(report_id)})

    if 'notification_emails' in report:
        notification_emails = report['notification_emails']
    else:
        notification_emails = []

    if email_address not in notification_emails:
        notification_emails.append(email_address)

    storage.update('reports', {'_id': ObjectId(report_id)},
                   {'$set': {'notification_emails': notification_emails}})

    return ''

@bp.errorhandler(NoModelError)
def report_gone(error):
    return render_template('report/no_model.html', msg=error), 410


@bp.errorhandler(ReportGoneError)
def report_gone(error):
    return render_template('report/gone.html', msg=error), 410


@bp.errorhandler(InvalidReportIdError)
def report_invalid_id(error):
    return render_template('report/invalid_id.html', msg=error), 400


@bp.errorhandler(NotFound)
def not_found(error):
    return render_template('report/not_found.html', msg=error), 404


@bp.errorhandler(BadRequest)
def bad_request(error):
    return render_template('report/bad_request.html', msg=error), 400


@bp.errorhandler(Exception)
def exception_error_handler(error):  # pragma: no cover
    _log.error(traceback.format_exc())
    return render_template('error.html', msg=error), 500
