from enum import Enum

from mongoengine import *


Charge = Enum('Charge', 'POSITIVE NEGATIVE NEUTRAL')
Hydrophobicity = Enum('Hydrophobicity', ' HYDROPHILIC NEUTRAL HYDROPHOBIC')

# TODO: Charge and hydrophobicity are stored as their enum's int value. It
#       would be nicer to create an EnumField for this.

class AminoAcid(EmbeddedDocument):
    code = StringField(min_length=3, max_length=3, required=True)
    letter = StringField(min_length=1, max_length=1)
    name = StringField(required=True)
    charge = IntField(required=True)
    hydrophobicity = IntField(required=True)
    size = IntField(required=True)

    _AMINO_ACIDS = {
        AminoAcid('ALA', 'A', 'Alanine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 2),
        AminoAcid('ARG', 'R', 'Arginine', Charge.POSITIVE.value,
            Hydrophobicity.HYDROPHILIC.value, 9),
        AminoAcid('ASN', 'N', 'Asparagine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHILIC.value, 6),
        AminoAcid('ASP', 'D', 'Aspartic Acid', Charge.NEGATIVE.value,
            Hydrophobicity.HYDROPHILIC,.value 6),
        AminoAcid('CYS', 'C', 'Cysteine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 3),
        AminoAcid('GLU', 'E', 'Glutamic Acid', Charge.NEGATIVE.value,
            Hydrophobicity.HYDROPHILIC.value, 7),
        AminoAcid('GLN', 'Q', 'Glutamine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHILIC.value, 7),
        AminoAcid('GLY', 'G', 'Glycine', Charge.NEUTRAL.value,
            Hydrophobicity.NEUTRAL.value, 1),
        AminoAcid('HIS', 'H', 'Histidine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHILIC.value, 8),
        AminoAcid('ILE', 'I', 'Isoleucine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 5),
        AminoAcid('LEU', 'L', 'Leucine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 5),
        AminoAcid('LYS', 'K', 'Lysine', Charge.POSITIVE.value,
            Hydrophobicity.HYDROPHILIC.value, 8),
        AminoAcid('MET', 'M', 'Methionine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 6),
        AminoAcid('PHE', 'F', 'Phenylalanine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 8),
        AminoAcid('PRO', 'P', 'Proline', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 4),
        AminoAcid('SER', 'S', 'Serine', Charge.NEUTRAL.value,
            Hydrophobicity.NEUTRAL.value, 3),
        AminoAcid('THR', 'T', 'Threonine', Charge.NEUTRAL.value,
            Hydrophobicity.NEUTRAL.value, 4),
        AminoAcid('TRP', 'W', 'Tryptophan', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 10),
        AminoAcid('TYR', 'Y', 'Tyrosine', Charge.NEUTRAL.value,
            Hydrophobicity.NEUTRAL.value, 9),
        AminoAcid('VAL', 'V', 'Valine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 4),

        # Non standard
        AminoAcid('SEC', 'U', 'Selenocysteine', Charge.NEUTRAL.value,
            Hydrophobicity.HYDROPHOBIC.value, 4),
        AminoAcid('PYL', 'O', 'Pyrrolysine', Charge.NEUTRAL.value,
            Hydrophobicity.NEUTRAL.value, 10),

        # Unknown
        AminoAcid('OTH', 'X', 'Other', Charge.NEUTRAL.value,
            Hydrophobicity.NEUTRAL.value, 0)
    }

    @classmethod
    def make_from_letter(cls, letter):
        m = filter(lambda aa: aa.letter == letter.upper(), cls._AMINO_ACIDS)
        if len(m) == 0:
            raise ValueError("'{}' is not an amino acid".format(letter))
        assert len(m) == 1
        return m[0]

    @classmethod
    def make_from_code(cls, code):
        m = filter(lambda aa: aa.code == code.upper(), cls._AMINO_ACIDS)
        if len(m) == 0:
            _log.warn("'{}' is not an amino acid".format(code))
            return filter(lambda aa: aa.letter == 'X', cls._AMINO_ACIDS)[0]
        assert len(m) == 1
        return m[0]

