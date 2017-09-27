import inspect
import logging
import re

from flask import Blueprint, render_template, request
from flask.json import jsonify
from bson.objectid import ObjectId

from hope.controllers.report import (create_report, get_status,
                                     get_overal_status)
from hope.frontend.dashboard.forms import InputForm
from hope.storage import storage


_log = logging.getLogger(__name__)

bp = Blueprint('api', __name__, url_prefix='/api')


@bp.route('/create/', methods=['POST'])
def create():
    """
    Creates a report.

    All parameters should be sent as form data.

    :param sequence: The protein sequence.
    :param position: The position of the mutation in the sequence.
    :param mutant: The mutant amino acid letter.
    :return: The id of the report.
    """
    form = InputForm(csrf_enabled=False)
    form.sequence.data = request.form.get('sequence', None)
    form.position.data = request.form.get('position', None, type=int)
    form.mutation.data = request.form.get('mutant', None)
    form.uniprot_ac.data = request.form.get('uniprot_ac', None)
    form.pdb_ac.data = request.form.get('pdb_ac', None)
    if form.validate_on_submit():
        try:
            report_id = create_report(form.sequence.data, form.position.data,
                                      form.mutation.data, form.pdb_ac.data,
                                      form.uniprot_ac.data)
        except ValueError as e:
            return jsonify(str(e))
        return jsonify({'id': str(report_id)}), 200
    return jsonify(form.errors), 400


@bp.route('/status/<report_id>/', methods=['GET'])
def status(report_id):
    """
    Get the status of a previous job submission.

    :param report_id: The id returned by a call to the create method.
    :return: Either PENDING, STARTED, SUCCESS, FAILURE, RETRY, or REVOKED.
    """
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})

    if report is None:
        _log.info("Report not found: {}".format(report_id))
        return jsonify({'error': 'Report not found'}), 404

    statuses = get_status(report)

    return jsonify({'statuses': statuses})


@bp.route('/statistics/', methods=['GET'])
def statistics():
    """
    Get the statistics for the total number of jobs in HOPE.

    :return: the number of PENDING, STARTED, SUCCESS, FAILURE and total number of jobs
    """
    reports = storage.find('reports', {})

    statistics = {'total': len(reports)}

    for report in reports:
        statuses = get_status(report)
        status = get_overal_status(statuses)

        if status not in statistics:
            statistics[status] = 0
        statistics[status] += 1

    return jsonify({'statistics': statistics})


@bp.route('/', methods=['GET'])
def api_doc():
    fs = [create, status, statistics]
    docs = {}
    for f in fs:
        src = inspect.getsourcelines(f)
        m = re.search(r"@bp\.route\('([\w\/<>]*)', methods=\['([A-Z]*)']\)",
                      src[0][0])
        if not m:  # pragma: no cover
            _log.debug("Unable to document function '{}'".format(f))
            continue

        url = m.group(1)
        method = m.group(2)
        docstring = inspect.getdoc(f)
        docs[url] = (method, docstring)
    return render_template('api/docs.html', docs=docs)
