import json
import logging

from flask import Blueprint, request, render_template, abort

from hope.controllers.domain import find_domains


_log = logging.getLogger(__name__)

bp = Blueprint('domains', __name__, url_prefix='/domains')


@bp.route("/input/", methods=['GET', 'POST'])
def input():
    if request.method == "POST":
        obj = json.loads(request.data)
        return render_template("domains/input.html", default_sequence=obj['sequence'])
    else:  # GET
        return render_template("domains/input.html", default_sequence='')


@bp.route("/get_domains/", methods=['POST'])
def get_domains():
    try:
        user_sequence = request.get_json()['sequence']
    except Exception as e:
        _log.warn(str(e))

        abort(400, description=str(e))

    domains = find_domains(user_sequence)

    return json.dumps({'domains': domains})
