from smtplib import SMTP

from hope.services.types import ServiceError


class MailService:
    def __init__(self, smtp_hostname=None):
        self.smtp_hostname = smtp_hostname

    def send(self, subject, sender, recipients, body):

        if self.smtp_hostname is None:
            raise ServiceError("smtp hostname is not set")

        message = ("From: {}\r\nTo: {}\r\nSubject: {}\r\n\r\n{}"
                   .format(sender, ';'.join(recipients), subject, body))

        with SMTP(self.smtp_hostname) as smtp:
            smtp.sendmail(sender, recipients, message)


mail = MailService()
