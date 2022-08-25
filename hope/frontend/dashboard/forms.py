import re
import logging

from flask_wtf import FlaskForm
from wtforms import validators
from wtforms.fields import HiddenField, IntegerField, TextAreaField, EmailField, SelectField
from wtforms.widgets import HiddenInput
from wtforms.validators import ValidationError

from hope.models import AminoAcid, ModelingMethod


_log = logging.getLogger(__name__)


class InputForm(FlaskForm):
    sequence = TextAreaField('Sequence')
    position = IntegerField(widget=HiddenInput())
    mutation = HiddenField()
    pdb_ac = HiddenField(filters=[lambda x: x or None])
    uniprot_ac = HiddenField(filters=[lambda x: x or None])
    modeling_method = SelectField(choices=[value.name.lower() for value in ModelingMethod])

    def validate_mutation(form, field):
        try:
            amino_acid = AminoAcid.make_from_letter(field.data)
        except Exception as exc:
            raise ValidationError(str(exc))


SPLIT_PATTERN = re.compile(r"[\.\-\,\:\(\)/\\ \r\n]", re.MULTILINE)
JOBID_PATTERN = re.compile(r"^[0-9a-f]{24}$")
UNIPROT_AC_PATTERN = re.compile(r"^[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2}$")
PDB_AC_PATTERN = re.compile(r"^[0-9][0-9a-zA-Z]{3}$")
MUTANT_RESNUM_PATTERN = re.compile(r"^[0-9]{1,5}$")
MUTANT_PATTERN = re.compile(r"^[ACDEFGHIKLMNOPQRSTUVWY]?[0-9]{1,5}[ACDEFGHIKLMNOPQRSTUVWY]$")
SEQUENCE_PATTERN = re.compile(r"[ACDEFGHIKLMNOPQRSTUVWY]+")


class ContainsJobIdOrMutant:
    def __call__(self, form, field):

        text = field.data

        words = SPLIT_PATTERN.split(text)

        joined_words = "".join(words)
        sequence_match = SEQUENCE_PATTERN.search(joined_words)
        has_sequence = False
        if sequence_match:
            sequence = sequence_match.group()
            if len(sequence) > 25:
                has_sequence = True

        has_resnum = False
        has_ac = False
        has_aa = False
        for word in words:
            if JOBID_PATTERN.match(word):
                return

            elif UNIPROT_AC_PATTERN.match(word) or PDB_AC_PATTERN.match(word):
                has_ac = True

            elif MUTANT_PATTERN.match(word):
                has_resnum = True
                has_aa = True

            elif MUTANT_RESNUM_PATTERN.match(word):
                has_resnum = True

            elif SEQUENCE_PATTERN.match(word) and len(word) == 1:
                has_aa = True

        if (has_sequence or has_ac) and has_aa and has_resnum:
            return

        raise ValidationError("Please submit a mutant or job identifier with your request.")


class SupportForm(FlaskForm):
    email = EmailField('Email',
                       [validators.DataRequired(), validators.Email()])
    body = TextAreaField('Body', [validators.DataRequired(), ContainsJobIdOrMutant(),
                                  validators.Regexp('^.*[A-Za-z].*$', flags=re.MULTILINE, message="Please fill in a text message here.")])
