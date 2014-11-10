from __future__ import print_function

from collections import namedtuple


# TODO: utils is a bad name, especially now the contents contain a model-like
#       object.


AminoAcid = namedtuple('AminoAcid', 'code letter')


_AMINO_ACIDS = (
    AminoAcid('ALA', 'A'), AminoAcid('ARG', 'R'), AminoAcid('ASN', 'N'),
    AminoAcid('ASP', 'D'), AminoAcid('CYS', 'C'), AminoAcid('GLU', 'E'),
    AminoAcid('GLN', 'Q'), AminoAcid('GLY', 'G'), AminoAcid('HIS', 'H'),
    AminoAcid('ILE', 'I'), AminoAcid('LEU', 'L'), AminoAcid('LYS', 'K'),
    AminoAcid('MET', 'M'), AminoAcid('PHE', 'F'), AminoAcid('PRO', 'P'),
    AminoAcid('SER', 'S'), AminoAcid('THR', 'T'), AminoAcid('TRP', 'W'),
    AminoAcid('TYR', 'Y'), AminoAcid('VAL', 'V')
)

assert len(_AMINO_ACIDS) == 20


def get_aa_code_for_letter(letter):
    matches = filter(lambda aa: aa.letter == letter, _AMINO_ACIDS)
    if len(matches) == 0:
        raise ValueError("'{}' is not an amino acid".format(letter))
    assert len(matches) == 1
    return matches[0].code


def get_aa_letter_for_code(code):
    matches = filter(lambda aa: aa.code == code, _AMINO_ACIDS)
    if len(matches) == 0:
        raise ValueError("'{}' is not an amino acid".format(code))
    assert len(matches) == 1
    return matches[0].letter
