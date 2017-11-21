import json
import logging

from flask import Blueprint, request, render_template, abort


_log = logging.getLogger(__name__)

bp = Blueprint('domains', __name__, url_prefix='/domains')


@bp.route("/input/", methods=['GET', 'POST'])
def input():
    if request.method == "POST":
        obj = json.loads(request.data)
        return render_template("domains/input.html", default_sequence=obj['sequence'])
    else:  # GET
        return render_template("domains/input.html", default_sequence='')


@bp.route("/get_domains_submit/", methods=['POST'])
def get_domains_submit():
    try:
        user_sequence = request.get_json()['sequence']
    except Exception as e:
        _log.warn(str(e))

        abort(400, description=str(e))

    from hope.tasks import find_domains
    result = find_domains.delay(user_sequence)

    return json.dumps({'job_id': result.task_id})


@bp.route("/get_domains_status/<job_id>/")
def get_domains_status(job_id):
    from hope.application import celery
    result = celery.AsyncResult(job_id)

    return json.dumps({'status': result.status})


@bp.route("/get_domains_results/<job_id>/")
def get_domains_results(job_id):
    from hope.application import celery
    result = celery.AsyncResult(job_id)

    return json.dumps({'domains': result.get()})
