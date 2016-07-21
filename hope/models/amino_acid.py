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


class AminoAcidFactory(object):
    _AMINO_ACIDS = {
        AminoAcid(code='ALA', letter='A', name='Alanine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=2),
        AminoAcid(code='ARG', letter='R', name='Arginine',
            charge=Charge.POSITIVE.value,
            hydrophobicity=Hydrophobicity.HYDROPHILIC.value, size=9),
        AminoAcid(code='ASN', letter='N', name='Asparagine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHILIC.value, size=6),
        AminoAcid(code='ASP', letter='D', name='Aspartic Acid',
            charge=Charge.NEGATIVE.value,
            hydrophobicity=Hydrophobicity.HYDROPHILIC.value, size=6),
        AminoAcid(code='CYS', letter='C', name='Cysteine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=3),
        AminoAcid(code='GLU', letter='E', name='Glutamic Acid',
            charge=Charge.NEGATIVE.value,
            hydrophobicity=Hydrophobicity.HYDROPHILIC.value, size=7),
        AminoAcid(code='GLN', letter='Q', name='Glutamine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHILIC.value, size=7),
        AminoAcid(code='GLY', letter='G', name='Glycine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.NEUTRAL.value, size=1),
        AminoAcid(code='HIS', letter='H', name='Histidine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHILIC.value, size=8),
        AminoAcid(code='ILE', letter='I', name='Isoleucine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=5),
        AminoAcid(code='LEU', letter='L', name='Leucine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=5),
        AminoAcid(code='LYS', letter='K', name='Lysine',
            charge=Charge.POSITIVE.value,
            hydrophobicity=Hydrophobicity.HYDROPHILIC.value, size=8),
        AminoAcid(code='MET', letter='M', name='Methionine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=6),
        AminoAcid(code='PHE', letter='F', name='Phenylalanine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=8),
        AminoAcid(code='PRO', letter='P', name='Proline',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=4),
        AminoAcid(code='SER', letter='S', name='Serine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.NEUTRAL.value, size=3),
        AminoAcid(code='THR', letter='T', name='Threonine',
            charge=Charge.NEUTRAL.value,
            hydrophobicity=Hydrophobicity.NEUTRAL.value, size=4),
        AminoAcid(code='TRP', letter='W', name='Tryptophan',
                charge=Charge.NEUTRAL.value,
                hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=10),
        AminoAcid(code='TYR', letter='Y', name='Tyrosine',
                charge=Charge.NEUTRAL.value,
                hydrophobicity=Hydrophobicity.NEUTRAL.value, size=9),
        AminoAcid(code='VAL', letter='V', name='Valine',
                charge=Charge.NEUTRAL.value,
                hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=4),

        # Non standard
        AminoAcid(code='SEC', letter='U', name='Selenocysteine',
                charge=Charge.NEUTRAL.value,
                hydrophobicity=Hydrophobicity.HYDROPHOBIC.value, size=4),
        AminoAcid(code='PYL', letter='O', name='Pyrrolysine',
                charge=Charge.NEUTRAL.value,
                hydrophobicity=Hydrophobicity.NEUTRAL.value, size=10),

        # Unknown
        AminoAcid(code='OTH', letter='X', name='Other',
                charge=Charge.NEUTRAL.value,
                hydrophobicity=Hydrophobicity.NEUTRAL.value, size=0)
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

