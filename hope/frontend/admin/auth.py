from functools import wraps
from flask import request, Response
from hashlib import md5
from flask import current_app as app

import logging
_log = logging.getLogger(__name__)

import os


def check_auth(username, password):
    """This function is called to check if a username /
    password combination is valid.
    """

    return username == os.environ['ADMIN_USERNAME'] and \
        md5(password.encode('utf-8')).hexdigest() == os.environ['ADMIN_PWHASH']


def authenticate():
    """Sends a 401 response that enables basic auth"""
    return Response(
    'Could not verify your access level for that URL.\n'
    'You have to login with proper credentials', 401,
    {'WWW-Authenticate': 'Basic realm="Login Required"'})


def requires_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or not check_auth(auth.username, auth.password):
            return authenticate()
        return f(*args, **kwargs)
    return decorated
