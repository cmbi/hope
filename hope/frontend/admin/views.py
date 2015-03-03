import logging

from bson.objectid import ObjectId
from flask import Blueprint, render_template, request
from flask.ext.paginate import Pagination

from hope.storage import storage
from hope.domain.report import get_status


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

    total = len(storage.find('features', {'sequence_id': user_sequence['_id']}))
    features = storage.aggregate('features',
                                 [{'$sort': {'type_': 1}},
                                  {'$skip': offset},
                                  {'$limit': limit}])

    pagination = Pagination(page=page, total=total, per_page=per_page,
                            record_name='reports', bs_version=3)

    return render_template('admin/info.html', report=report, features=features,
                           pagination=pagination)


@bp.route('/errors/<report_id>/', methods=['GET'])
def errors(report_id):
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    statuses = get_status(report)
    statuses = filter(lambda ts: ts['status'] == 'FAILURE', statuses)

    return render_template('admin/errors.html', failures=statuses)
