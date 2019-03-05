import os

from nose.tools import with_setup

from hope import settings
from hope.services.mail import mail


def setup():
    mail.smtp_hostname = os.environ['MAIL_SERVER']


def shutdown():
    pass


@with_setup(setup, shutdown)
def test_send_mail():
    mail.send('test', settings.NOTIFICATION_SENDER, settings.ADMINISTRATOR_EMAIL,
              "This is a test!")
