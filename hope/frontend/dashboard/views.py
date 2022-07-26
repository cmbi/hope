import logging

from flask import Blueprint, current_app, render_template, request

from hope.frontend.dashboard.forms import SupportForm
from hope.services.mail import mail
from hope.controllers.access import is_blocked_ip

_log = logging.getLogger(__name__)

bp = Blueprint('dashboard', __name__)


@bp.route('/', methods=['GET'])
def index():
    return render_template('dashboard/index.html')


@bp.route('/about/', methods=['GET'])
def about():
    return render_template('dashboard/about.html')


@bp.route('/method/', methods=['GET'])
def method():
    return render_template('dashboard/method.html')


@bp.route('/support/', methods=['GET', 'POST'])
def support():
    form = SupportForm()

    if form.validate_on_submit():
        client_ip = request.remote_addr
        if 'X-Forwarded-For' in request.headers:
            client_ip = request.headers['X-Forwarded-For'].split(',')[0].strip()

        email = form.email.data
        body = form.body.data
        if is_blocked_ip(client_ip):
            raise ValueError("Your IP-address {} is on the blocked list".format(client_ip))
        else:
            body += "\n\nThis request was submitted from {}".format(client_ip)

            mail.send("Support Request", email,
                      [current_app.config["ADMINISTRATOR_EMAIL"],
                       "Hanka.Venselaar@radboudumc.nl"],
                       body)

            return render_template('dashboard/support_sent.html')

    return render_template('dashboard/support.html', form=form)


@bp.errorhandler(Exception)
def exception_error_handler(error):  # pragma: no cover
    import traceback
    _log.error("Unhandled exception:\n{}".format(traceback.format_exc()))
    return render_template('error.html', msg=error), 500
