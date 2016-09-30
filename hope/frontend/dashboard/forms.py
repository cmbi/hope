from flask_wtf import FlaskForm
from wtforms import validators
from wtforms.fields import HiddenField, IntegerField, TextAreaField
from wtforms.fields.html5 import EmailField
from wtforms.widgets import HiddenInput


class InputForm(FlaskForm):
    sequence = TextAreaField('Sequence')
    position = IntegerField(widget=HiddenInput())
    mutation = HiddenField()


class SupportForm(FlaskForm):
    email = EmailField('Email',
                       [validators.DataRequired(), validators.Email()])
    body = TextAreaField('Body')
