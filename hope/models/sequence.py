from mongoengine import *

from hope.models.amino_acid import AminoAcid


class Sequence(Document):
    ac_code = StringField(required=True)
    amino_acids = EmbeddedListField(AminoAcid, required=True)

    @classmethod
    def make_from_string(cls, ac_code, residues):
        assert isinstance(residues, basestring)
        amino_acids = []
        for residue in residues:
            amino_acids.append(AminoAcid.make_from_letter(residue))
        return Sequence(ac_code=ac_code, amino_acids=amino_acids)

    def get_amino_acid(self, position):
        return residues[position + 1]
