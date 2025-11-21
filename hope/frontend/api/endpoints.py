import inspect
import logging
import re
import os

from flask import request
from flask import Blueprint, render_template, request
from flask.json import jsonify
from bson.objectid import ObjectId

from hope.models import AminoAcid
from hope.controllers.report import (create_report, get_status,
                                     get_overal_status)
from hope.frontend.dashboard.forms import InputForm
from hope.storage import storage
from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.domain.sequence.providers.whatif import WhatifSequenceProvider


_log = logging.getLogger(__name__)

bp = Blueprint('api', __name__, url_prefix='/api')


P_PROTEIN_SEQUENCE = re.compile(r'^[ACDEFGHIKLMNOPQRSTUVWY]+$', re.IGNORECASE)


@bp.route('/create/', methods=['POST'])
def create():
    """
    Creates a report.

    All parameters should be sent as form data.

    :param sequence: The optional protein sequence, otherwise send an accession code.
    :param uniprot_ac: The optional uniprot accession code.
    :param pdb_ac: The optional pdb accession code.
    :param position: The position of the mutation in the sequence.
    :param mutant: The mutant amino acid letter.
    :param modeling_method: 'original' or 'alphafold'
    :return: The id of the report.
    """
    form = InputForm(csrf_enabled=False)
    form.position.data = request.form.get('position', None, type=int)
    form.mutation.data = request.form.get('mutant', None)

    # Check that the mutant is valid:
    try:
        AminoAcid.make_from_letter(form.mutation.data)
    except Exception as ex:
        return jsonify(str(ex)), 400

    # If accession codes are provided, use their sequences:
    if 'uniprot_ac' in request.form:
        form.uniprot_ac.data = request.form.get('uniprot_ac', None)
        sequence = UniprotSequenceProvider.get_sequence(form.uniprot_ac.data)
        form.sequence.data = ''.join([r for r in sequence if r != 'X'])
    elif 'pdb_ac' in request.form:
        form.pdb_ac.data = request.form.get('pdb_ac', None)
        sequence = WhatifSequenceProvider.get_sequence(form.pdb_ac.data)
        form.sequence.data = ''.join([r for r in sequence if r != 'X'])
    elif 'sequence' in request.form:
        form.sequence.data = request.form.get('sequence', None)
    else:
        return jsonify({'error': 'Missing input sequence'}), 400

    from flask import current_app as app

    if len(form.sequence.data) > app.config['MAX_INPUT_SEQUENCE_LENGTH']:
        return jsonify({'error': f"Input sequence is too long. (max. {app.config['MAX_INPUT_SEQUENCE_LENGTH']} AA)"}), 400
    elif len(form.sequence.data) < 25:
        return jsonify({'error': 'Input sequence is too short. (min. 25 AA)'}), 400
    elif len(form.sequence.data) < form.position.data:
        return jsonify({'error': 'Input sequence is shorter than the given mutation position'}), 400
    elif not P_PROTEIN_SEQUENCE.match(form.sequence.data):
        return jsonify({'error': 'Input sequence contains invalid characters'}), 400

    if form.sequence.data[form.position.data - 1] == form.mutation.data:
        return jsonify({'error': 'Wildtype and mutant must differ'}), 400

    client_ip = request.remote_addr
    if 'X-Forwarded-For' in request.headers:
        client_ip = request.headers['X-Forwarded-For'].split(',')[0].strip()

    if form.validate_on_submit():
        try:
            report_id = create_report(form.sequence.data, form.position.data,
                                      form.mutation.data, form.pdb_ac.data,
                                      form.uniprot_ac.data,
                                      form.modeling_method.data,
                                      client_ip)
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


@bp.route('/error/<report_id>/', methods=['GET'])
def error(report_id):
    """
    Get the error message for a previous job submission
    """
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})

    if report is None:
        _log.info("Report not found: {}".format(report_id))
        return jsonify({'error': 'Report not found'}), 404

    status_values = get_status(report)
    if not any([s['status'] == "FAILURE" for s in status_values]):
        return jsonify({'error': 'This report has no failure status'})

    for task in report['tasks']:
        if 'error' in task:
            if task['error'] == 'internal_error':
                return jsonify({'error': ('HOPE failed to create your report due to an unforseen server error. ' +
                                          'The system administrator has been notified. Please come back to try again later.')})
            elif task['error'] == 'service_error':
                return jsonify({'error': ('HOPE failed to create your report due to an external server error. ' +
                                          'We will contact these severs and try to solve the problem soon. Please come back to try again soon.')})
            elif task['error'] == 'structure_alignment_error':
                return jsonify({'error': ('HOPE failed to align your selected residue to a structure/model. ' +
                                          'This means that we cannot provide any structural images of this mutation at this time. ' +
                                          'The report is still available.')})

    return jsonify({'error': 'HOPE failed to create your report. The system administrator has been notified'})


@bp.route('/count_reports/', methods=['GET'])
def count_reports():
    q = request.args.get('q', '')

    qs = {}
    if q != '':
        qs = _parse_report_filter(q)

    reports = storage.find('reports', qs);

    query_status = _parse_report_status(q)
    if query_status is not None:
        status_reports = []
        for report in reports:
            statuses = get_status(report)
            report_status = get_overal_status(statuses)
            if report_status == query_status:
                status_reports.append(reports)

        reports = status_reports

    return jsonify({'report_count': len(reports)})


@bp.route('/get_reports/', methods=['GET'])
def get_reports():
    offset = int(request.args.get('offset', 0))
    limit = int(request.args.get('limit', 10))
    q = request.args.get('q', '')

    qs = {}
    if q != '':
        qs = _parse_report_filter(q)

    query_status = _parse_report_status(q)
    if query_status is not None:
        reports = storage.aggregate('reports',
                [{'$match': qs},
                 {'$sort': {'created_on': -1}}])
    else:
        reports = storage.aggregate('reports',
                [{'$match': qs},
                 {'$sort': {'created_on': -1}},
                 {'$skip': offset},
                 {'$limit': limit}])

    # Lookup the status
    for report in reports:
        statuses = get_status(report)

        # Place task status values in the report
        for ts in statuses:
            for task in report['tasks']:
                if task['name'] == ts['name']:
                    task['status'] = ts['status']

        report['status'] = get_overal_status(statuses)

        # These must be converted to string for the json object:
        report['_id'] = str(report['_id'])
        report['created_on'] = report['created_on'].strftime('%Y-%m-%d %H:%M:%S.%f')

    if 'status' in q:
        status_reports = list(filter(lambda report: report['status'] == query_status, reports))

        reports = status_reports[offset: offset + limit]

    return  jsonify({'reports': reports})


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
    return render_template('api/docs.html', docs=docs, http_host=request.headers.get("HTTP_X_FORWARDED_SERVER", "https://www3.cmbi.umcn.nl"))


def _parse_report_status(q):
    if q != '':
        filters = q.split(' ')
        for f in filters:
            if ':' in f:
                exp = f.split(':')
                context = exp[0]
                stmt = exp[1]

                if context == 'status':
                    return stmt.upper()

    return None

def _parse_report_filter(q):
    qs = []
    if q != '':
        filters = q.split(' ')
        for f in filters:
            if ':' in f:
                exp = f.split(':')
                context = exp[0]
                stmt = exp[1]

                if context == "status":
                    continue
                elif context == "sequence":
                    qs.append({'sequence': stmt})
                elif context == "position":
                    stmt = int(stmt)
                    qs.append({'$or': [
                        {'position': stmt},
                        {'beg': {'$lte': stmt}, 'end': {'$gte': stmt}},
                        {'pos_from': stmt},
                        {'pos_to': stmt}
                    ]})
                elif context == "mutant":
                    qs.append({'mutant': stmt})
                else:
                    raise Exception("{} is not a valid filter".format(f))
            else:
                qs.append({'_id': ObjectId(f)})

    if len(qs) > 0:
        return {'$and': qs}
    else:
        return {}
