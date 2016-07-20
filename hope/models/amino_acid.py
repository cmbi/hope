from enum import Enum

from mongoengine import *

# TODO: Create custom field for this?

class AminoAcid(Document):
    


    Charge = Enum('Charge', 'POSITIVE NEGATIVE NEUTRAL')
    Hydrophobicity = Enum('Hydrophobicity', ' HYDROPHILIC NEUTRAL HYDROPHOBIC')

    _AMINO_ACIDS = {
        AminoAcid('ALA', 'A', 'Alanine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 2),
        AminoAcid('ARG', 'R', 'Arginine',
                  Charge.POSITIVE, Hydrophobicity.HYDROPHILIC, 9),
        AminoAcid('ASN', 'N', 'Asparagine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHILIC, 6),
        AminoAcid('ASP', 'D', 'Aspartic Acid',
                  Charge.NEGATIVE, Hydrophobicity.HYDROPHILIC, 6),
        AminoAcid('CYS', 'C', 'Cysteine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 3),
        AminoAcid('GLU', 'E', 'Glutamic Acid',
                  Charge.NEGATIVE, Hydrophobicity.HYDROPHILIC, 7),
        AminoAcid('GLN', 'Q', 'Glutamine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHILIC, 7),
        AminoAcid('GLY', 'G', 'Glycine',
                  Charge.NEUTRAL, Hydrophobicity.NEUTRAL, 1),
        AminoAcid('HIS', 'H', 'Histidine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHILIC, 8),
        AminoAcid('ILE', 'I', 'Isoleucine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 5),
        AminoAcid('LEU', 'L', 'Leucine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 5),
        AminoAcid('LYS', 'K', 'Lysine',
                  Charge.POSITIVE, Hydrophobicity.HYDROPHILIC, 8),
        AminoAcid('MET', 'M', 'Methionine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 6),
        AminoAcid('PHE', 'F', 'Phenylalanine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 8),
        AminoAcid('PRO', 'P', 'Proline',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 4),
        AminoAcid('SER', 'S', 'Serine',
                  Charge.NEUTRAL, Hydrophobicity.NEUTRAL, 3),
        AminoAcid('THR', 'T', 'Threonine',
                  Charge.NEUTRAL, Hydrophobicity.NEUTRAL, 4),
        AminoAcid('TRP', 'W', 'Tryptophan',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 10),
        AminoAcid('TYR', 'Y', 'Tyrosine',
                  Charge.NEUTRAL, Hydrophobicity.NEUTRAL, 9),
        AminoAcid('VAL', 'V', 'Valine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 4),

        # Non standard
        AminoAcid('SEC', 'U', 'Selenocysteine',
                  Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 4),
        AminoAcid('PYL', 'O', 'Pyrrolysine',
                  Charge.NEUTRAL, Hydrophobicity.NEUTRAL, 10),

        # Unknown
        AminoAcid('OTH', 'X', 'Other',
                  Charge.NEUTRAL, Hydrophobicity.NEUTRAL, 0)
    }

    def __init__(self, code, letter, name, charge, hydrophobicity, size):
        self._code = code
        self._letter = letter
        self._name = name
        self._charge = charge
        self._hydrophobicity = hydrophobicity
        self._size = size

    @property
    def code(self):
        return self._code

    @property
    def letter(self):
        return self._letter

    @property
    def name(self):
        return self._name

    @property
    def charge(self):
        return self._charge

    @property
    def hydrophobicity(self):
        return self._hydrophobicity

    @property
    def size(self):
        return self._size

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
