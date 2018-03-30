from smtplib import SMTP


def send_mail(subject, sender, recipients, body):

    message = ("From: {}\r\nTo: {}\r\nSubject: {}\r\n\r\n{}"
               .format(sender, ';'.join(recipients), subject, body))

    with SMTP('localhost') as smtp:
        smtp.sendmail(sender, recipients, message)
