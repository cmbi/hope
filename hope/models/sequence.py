from mongoengine import *

# TODO: Serializer for AminoAcid or just embed it?
from hope.models.amino_acid import AminoAcid


class Sequence(Document):
    ac_code = StringField(required=True)
    residues = ListField(AminoAcid, required=True)

    def get_residues(self, position):
        return residues[position + 1]
