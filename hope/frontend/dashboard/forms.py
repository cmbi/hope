from flask_wtf import Form
from wtforms.fields import HiddenField, IntegerField, TextAreaField
from wtforms.widgets import HiddenInput


class InputForm(Form):
    sequence = TextAreaField(u'Sequence')
    position = IntegerField(widget=HiddenInput())
    mutation = HiddenField()
