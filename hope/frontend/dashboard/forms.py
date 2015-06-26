from flask_wtf import Form
from wtforms import validators
from wtforms.fields import HiddenField, IntegerField, TextAreaField
from wtforms.fields.html5 import EmailField
from wtforms.widgets import HiddenInput


class InputForm(Form):
    sequence = TextAreaField(u'Sequence')
    position = IntegerField(widget=HiddenInput())
    mutation = HiddenField()


class SupportForm(Form):
    email = EmailField(u'Email',
                       [validators.DataRequired(), validators.Email()])
    body = TextAreaField(u'Body')
