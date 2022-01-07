import logging
from enum import Enum

from bson.binary import Binary
from bson.codec_options import TypeCodec


_log = logging.getLogger(__name__)

Charge = Enum('Charge', 'POSITIVE NEGATIVE NEUTRAL')
Hydrophobicity = Enum('Hydrophobicity', ' HYDROPHILIC NEUTRAL HYDROPHOBIC')


class AminoAcid(object):

    @staticmethod
    def make_from_letter(letter):
        matches = [aa for aa in _AMINO_ACIDS if aa.letter == letter.upper()]
        if len(matches) == 0:
            raise ValueError("'{}' is not an amino acid".format(letter))
        assert len(matches) == 1
        return matches[0]

    @staticmethod
    def make_from_code(code):
        matches = [aa for aa in _AMINO_ACIDS if aa.code == code.upper()]
        if len(matches) == 0:
            _log.debug("'{}' is not an amino acid".format(code))
            return AminoAcid.OTHER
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


class AminoAcidTransform(TypeCodec):
    """
    Encoder and decoder for the AminoAcid type so it can be persisted to a
    mongodb document store.
    """

    python_type=AminoAcid
    bson_type=Binary

    def transform_python(self, doc):
        for key, value in doc.items():
            if isinstance(value, AminAcid):
                doc[key] = Binary(value.letter.encode(), 128)

            elif isinstance(value, dict):
                doc[key] = self.transform_python(value)

        return doc

    def transform_bson(self, value):
        for key, value in doc.items():
            if isinstance(value, Binary) and value.subtype == 128:
                doc[key] = AminoAcid.make_from_letter(value.decode())

            elif isinstance(value, dict):
                doc[key] = self.transform_bson(value)

        return doc


assert len(_AMINO_ACIDS) == 23
assert len(list([aa for aa in _AMINO_ACIDS if aa.charge == Charge.NEUTRAL])) == 19
assert len(list([aa for aa in _AMINO_ACIDS if aa.charge == Charge.POSITIVE])) == 2
assert len(list([aa for aa in _AMINO_ACIDS if aa.charge == Charge.NEGATIVE])) == 2
assert len(list([aa for aa in _AMINO_ACIDS if aa.hydrophobicity == Hydrophobicity.NEUTRAL])) == 6
assert len(list([aa for aa in _AMINO_ACIDS if aa.hydrophobicity == Hydrophobicity.HYDROPHOBIC])) == 10
assert len(list([aa for aa in _AMINO_ACIDS if aa.hydrophobicity == Hydrophobicity.HYDROPHILIC])) == 7
assert Hydrophobicity.HYDROPHILIC.value < Hydrophobicity.NEUTRAL.value
assert Hydrophobicity.NEUTRAL.value < Hydrophobicity.HYDROPHOBIC.value
