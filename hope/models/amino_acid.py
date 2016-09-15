import logging
from collections import namedtuple
from enum import Enum

from bson.binary import Binary
from pymongo.son_manipulator import SONManipulator

__all__ = ['AminoAcid', 'Charge', 'Hydrophobicity']

_log = logging.getLogger(__name__)


Charge = Enum('Charge', 'POSITIVE NEGATIVE NEUTRAL')
Hydrophobicity = Enum('Hydrophobicity', ' HYDROPHILIC NEUTRAL HYDROPHOBIC')
AminoAcid = namedtuple('AminoAcid', ['code', 'letter', 'name', 'charge',
                                     'hydrophobicity', 'size'])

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

# TODO: Make these class functions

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


def get_aa_for_letter(letter):
    matches = filter(lambda aa: aa.letter == letter.upper(), _AMINO_ACIDS)
    if len(matches) == 0:
        raise ValueError("'{}' is not an amino acid".format(letter))
    assert len(matches) == 1
    return matches[0]


def get_aa_for_code(code):
    matches = filter(lambda aa: aa.code == code.upper(), _AMINO_ACIDS)
    if len(matches) == 0:
        _log.warn("'{}' is not an amino acid".format(code))
        return filter(lambda aa: aa.letter == 'X', _AMINO_ACIDS)[0]
    assert len(matches) == 1
    return matches[0]


def get_aa_code_for_letter(letter):
    aa = get_aa_for_letter(letter)
    return aa.code


def get_aa_letter_for_code(code):
    aa = get_aa_for_code(code)
    return aa.letter


def aa_differ(aa1, aa2):
    return (aa1.charge != aa2.charge or
            aa1.hydrophobicity != aa2.hydrophobicity or
            aa1.size != aa2.size)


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
                son[key] = get_aa_for_letter(value)
            elif isinstance(value, dict):
                son[key] = self.transform_outgoing(value, collection)
        return son
