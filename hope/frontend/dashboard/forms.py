import re

from flask_wtf import FlaskForm
from wtforms import validators
from wtforms.fields import HiddenField, IntegerField, TextAreaField
from wtforms.fields.html5 import EmailField
from wtforms.widgets import HiddenInput
from wtforms.validators import ValidationError

from hope.models import AminoAcid


class InputForm(FlaskForm):
    sequence = TextAreaField('Sequence')
    position = IntegerField(widget=HiddenInput())
    mutation = HiddenField()
    pdb_ac = HiddenField(filters=[lambda x: x or None])
    uniprot_ac = HiddenField(filters=[lambda x: x or None])

    def validate_mutation(form, field):
        try:
            amino_acid = AminoAcid.make_from_letter(field.data)
        except Exception as exc:
            raise ValidationError(str(exc))


class SupportForm(FlaskForm):
    email = EmailField('Email',
                       [validators.DataRequired(), validators.Email()])
    body = TextAreaField('Body', [validators.DataRequired(),
                                  validators.Regexp('^.*[A-Za-z].*$', flags=re.MULTILINE, message="Please fill in a text message here.")])
