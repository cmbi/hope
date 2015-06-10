import logging

from bson.objectid import ObjectId
from flask import (abort, Blueprint, flash, redirect, render_template, request,
                   Response, url_for)
from flask.ext.paginate import Pagination

from hope.storage import storage
from hope.domain.report import get_status
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)

bp = Blueprint('admin', __name__, url_prefix='/admin')


@bp.route('/', methods=['GET'])
def reports():
    try:
        page = int(request.args.get('page', 1))
    except ValueError:
        page = 1

    per_page = 10
    offset = per_page * (page - 1)
    limit = per_page
    total = len(storage.find('reports', {}))
    reports = storage.aggregate('reports',
                                [{'$sort': {'created_on': -1}},
                                 {'$skip': offset},
                                 {'$limit': limit}])
    pagination = Pagination(page=page, total=total, per_page=per_page,
                            record_name='reports', bs_version=3)

    # Lookup the status
    for report in reports:
        statuses = get_status(report)
        status_values = [ts['status'] for ts in statuses]

        # The order of the if statements below is important
        if all([s == "SUCCESS" for s in status_values]):
            report['status'] = "SUCCESS"
        else:
            if any([s == "FAILURE" for s in status_values]):
                report['status'] = "FAILURE"
            elif any([s == "STARTED" for s in status_values]):
                report['status'] = "STARTED"
            elif all([s == "PENDING" for s in status_values]):
                report['status'] = "PENDING"
            elif any([s == "SUCCESS" for s in status_values]):
                report['status'] = "STARTED"
            else:
                raise ValueError("Unexpected report status")
    return render_template('admin/reports.html', reports=reports,
                           pagination=pagination)


@bp.route("/delete/<report_id>/", methods=['GET'])
def delete(report_id):
    """
    Delete the report with the given id, and all related data.
    """

    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    if report is None:
        abort(404)

    sequences = storage.find('sequences', {'report_id': report['_id']})
    for sequence in sequences:
        storage.remove('features', {'sequence_id': sequence['_id']})
    storage.remove('sequences', {'report_id': report['_id']})
    storage.remove('reports', {'_id': ObjectId(report_id)})

    return redirect(url_for('admin.reports'))


@bp.route('/info/<report_id>/', methods=['GET'])
def info(report_id):
    try:
        page = int(request.args.get('page', 1))
    except ValueError:
        page = 1

    per_page = 10
    offset = per_page * (page - 1)
    limit = per_page

    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    user_sequence = storage.find_one(
        'sequences', {'report_id': report['_id'], 'source': 'user'})

    q = request.args.get('q', '')
    qs = {}
    try:
        qs = _parse_filter(q)
        qs['$and'].append({'sequence_id': user_sequence['_id']})
    except Exception as e:
        flash(str(e), 'danger')
        qs['$and'] = [{'sequence_id': user_sequence['_id']}]

    total = len(storage.find('features', qs))
    features = storage.aggregate('features', [{'$match': qs},
                                              {'$sort': {'type_': 1}},
                                              {'$skip': offset},
                                              {'$limit': limit}])

    pagination = Pagination(page=page, total=total, per_page=per_page,
                            record_name='reports', bs_version=3)

    sequences = storage.find('sequences', {'report_id': report['_id']})

    return render_template('admin/info.html', report=report, features=features,
                           sequences=sequences, pagination=pagination, q=q)


@bp.route('/errors/<report_id>/', methods=['GET'])
def errors(report_id):
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    statuses = get_status(report)
    statuses = filter(lambda ts: ts['status'] == 'FAILURE', statuses)

    return render_template('admin/errors.html', failures=statuses)


@bp.route('/download/structure/<report_id>.pdb', methods=['GET'])
def download_structure(report_id):
    _log.info("Downloading structure for report '{}'".format(report_id))

    sequence = storage.find_one('sequences', {
        'report_id': ObjectId(report_id),
        'source': 'yasara'})

    if sequence:
        ac_code = sequence['accession_code']
    else:
        report = storage.find_one('reports', {'_id': ObjectId(report_id)})
        if not report or not report['best_blast_pdb']:
            abort(404)
        ac_code = report['best_blast_pdb']['id']
    _log.debug("Downloading PDB for accession code '{}'".format(ac_code))
    pdb_data = whatif.call('DownloadPDB', ac_code)

    return Response(pdb_data, mimetype='chemical/x-pdb')


def _parse_filter(q):
    qs = []
    if q != '':
        filters = q.split(' ')
        for f in filters:
            if ':' in f:
                exp = f.split(':')
                context = exp[0]
                stmt = exp[1]

                if context == "type":
                    qs.append({'type_': stmt})
                elif context == "position":
                    stmt = int(stmt)
                    qs.append({'$or': [
                        {'position': stmt},
                        {'beg': {'$lte': stmt}, 'end': {'$gte': stmt}},
                        {'pos_from': stmt},
                        {'pos_to': stmt}
                    ]})
                elif context == "source" or context == "note":
                    qs.append({context: stmt})
                elif context == "score":
                    stmt = float(stmt)
                    qs.append({context: stmt})
                else:
                    raise Exception("{} is not a valid filter".format(f))
            else:
                qs.append({'type_': f})

    qs = {'$and': qs}
    return qs
