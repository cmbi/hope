import logging
from enum import Enum

from bson.binary import Binary
from pymongo.son_manipulator import SONManipulator


_log = logging.getLogger(__name__)

Charge = Enum('Charge', 'POSITIVE NEGATIVE NEUTRAL')
Hydrophobicity = Enum('Hydrophobicity', ' HYDROPHILIC NEUTRAL HYDROPHOBIC')


class AminoAcid(object):

    @staticmethod
    def make_from_letter(letter):
        matches = filter(lambda aa: aa.letter == letter.upper(), _AMINO_ACIDS)
        if len(matches) == 0:
            raise ValueError("'{}' is not an amino acid".format(letter))
        assert len(matches) == 1
        return matches[0]

    @staticmethod
    def make_from_code(code):
        matches = filter(lambda aa: aa.code == code.upper(), _AMINO_ACIDS)
        if len(matches) == 0:
            _log.warn("'{}' is not an amino acid".format(code))
            return filter(lambda aa: aa.letter == 'X', _AMINO_ACIDS)[0]
        assert len(matches) == 1
        return matches[0]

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

    def different_to(self, other):
        return (self.charge != other.charge or
                self.hydrophobicity != other.hydrophobicity or
                self.size != other.size)


_AMINO_ACIDS = (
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
)

# Create a property on AminoAcid for each amino acid. This allows
# `AminoAcid.PROLINE`.
for aa in _AMINO_ACIDS:
    setattr(AminoAcid, aa.name.upper().replace(' ', '_'), aa)


class AminoAcidTransform(SONManipulator):
    """
    Encoder and decoder for the AminoAcid type so it can be persisted to a
    mongodb document store.
    """

    def transform_incoming(self, son, collection):
        for (key, value) in son.items():
            if isinstance(value, AminoAcid):
                son[key] = Binary(value.letter, 128)
            elif isinstance(value, dict):
                son[key] = self.transform_incoming(value, collection)
        return son

    def transform_outgoing(self, son, collection):
        for (key, value) in son.items():
            if isinstance(value, Binary) and value.subtype == 128:
                son[key] = AminoAcid.make_from_letter(value)
            elif isinstance(value, dict):
                son[key] = self.transform_outgoing(value, collection)
        return son


assert len(_AMINO_ACIDS) == 23
assert len(filter(lambda aa: aa.charge == Charge.NEUTRAL, _AMINO_ACIDS)) == 19
assert len(filter(lambda aa: aa.charge == Charge.POSITIVE, _AMINO_ACIDS)) == 2
assert len(filter(lambda aa: aa.charge == Charge.NEGATIVE, _AMINO_ACIDS)) == 2
assert len(filter(lambda aa: aa.hydrophobicity == Hydrophobicity.NEUTRAL,
                  _AMINO_ACIDS)) == 6
assert len(filter(lambda aa: aa.hydrophobicity == Hydrophobicity.HYDROPHOBIC,
                  _AMINO_ACIDS)) == 10
assert len(filter(lambda aa: aa.hydrophobicity == Hydrophobicity.HYDROPHILIC,
                  _AMINO_ACIDS)) == 7

assert Hydrophobicity.HYDROPHILIC.value < Hydrophobicity.NEUTRAL.value
assert Hydrophobicity.NEUTRAL.value < Hydrophobicity.HYDROPHOBIC.value
