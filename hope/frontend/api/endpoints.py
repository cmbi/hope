import inspect
import logging
import re

from flask import Blueprint, render_template
from flask.json import jsonify
from bson.objectid import ObjectId

from hope.storage import storage


_log = logging.getLogger(__name__)

bp = Blueprint('api', __name__, url_prefix='/api')


@bp.route('/status/<report_id>/', methods=['GET'])
def get_status(report_id):
    """
    Get the status of a previous job submission.

    :param report_id: The id returned by a call to the create method.
    :return: Either PENDING, STARTED, SUCCESS, FAILURE, RETRY, or REVOKED.
    """
    report = storage.find_one('reports', {'_id': ObjectId(report_id)})
    celery_ids = report['celery_ids']

    from hope.application import celery
    statuses = {}
    for celery_id in celery_ids:
        async_result = celery.AsyncResult(celery_id[0])
        statuses[celery_id[1]] = async_result.status

    return jsonify(statuses)


@bp.route('/', methods=['GET'])
def api_doc():
    fs = [get_status]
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


@bp.route('/example', methods=['GET'])
def api_example():
    return render_template('api/example.html')
