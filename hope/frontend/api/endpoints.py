import inspect
import logging
import re

from flask import Blueprint, render_template
from flask.json import jsonify


_log = logging.getLogger(__name__)

bp = Blueprint('api', __name__, url_prefix='/api')


@bp.route('/status/<id>/', methods=['GET'])
def get_status(id):
    """
    Get the status of a previous job submission.

    :param id: The id returned by a call to the create method.
    :return: Either PENDING, STARTED, SUCCESS, FAILURE, RETRY, or REVOKED.
    """
    from hope.application import celery

    result = celery.AsyncResult(id)
    return jsonify({'status': result.status})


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
