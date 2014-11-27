import logging
from collections import namedtuple, OrderedDict
from enum import Enum
from namedlist import namedlist, NO_DEFAULT


__all__ = ['AminoAcid', 'Charge', 'Hydrophobicity', 'Feature', 'Report',
           'Sequence']

_log = logging.getLogger(__name__)


Report = namedlist(
    'Report',
    OrderedDict((
        ('position', NO_DEFAULT),
        ('mutant', NO_DEFAULT),
        ('sequences', NO_DEFAULT),
        ('best_blast_pdb', None),
        ('best_blast_su', None),
        ('stills', []),
        ('movies', []),
        ('tasks', [
            {"name": "blast_pdb", "id": None},
            {"name": "blast_swissprot_uniprot", "id": None},
            {"name": "gather_das_data", "id": None},
            {"name": "gather_esp_data", "id": None},
            {"name": "gather_interpro_data", "id": None},
            {"name": "gather_pisa_data", "id": None},
            {"name": "gather_structure_model_data", "id": None},
            {"name": "gather_uniprot_data", "id": None},
            {"name": "gather_hssp_data", "id": None},
            {"name": "create_stills", "id": None},
            {"name": "create_movies", "id": None}]),)))
Sequence = namedlist('Sequence', 'accession_code residues source features')
Feature = namedlist('Feature', 'type_ class_ start end source note properties')
Charge = Enum('Charge', 'POSITIVE NEGATIVE NEUTRAL')
Hydrophobicity = Enum('Hydrophobicity', ' HYDROPHILIC NEUTRAL HYDROPHOBIC')
AminoAcid = namedtuple('AminoAcid', ['code', 'letter', 'name', 'charge',
                                     'hydrophobicity', 'size'])

# TODO: java code had more amino acids than the standard 20. Is this required?
_AMINO_ACIDS = (
    AminoAcid('ALA', 'A', 'Alanine',
              Charge.NEUTRAL, Hydrophobicity.HYDROPHOBIC, 2),
    AminoAcid('ARG', 'R', 'Arganine',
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
    AminoAcid('OTH', 'X', 'Other',
              Charge.NEUTRAL, Hydrophobicity.NEUTRAL, 0)
)

assert len(_AMINO_ACIDS) == 21
assert len(filter(lambda aa: aa.charge == Charge.NEUTRAL, _AMINO_ACIDS)) == 17
assert len(filter(lambda aa: aa.charge == Charge.POSITIVE, _AMINO_ACIDS)) == 2
assert len(filter(lambda aa: aa.charge == Charge.NEGATIVE, _AMINO_ACIDS)) == 2
assert len(filter(lambda aa: aa.hydrophobicity == Hydrophobicity.NEUTRAL,
                  _AMINO_ACIDS)) == 5
assert len(filter(lambda aa: aa.hydrophobicity == Hydrophobicity.HYDROPHOBIC,
                  _AMINO_ACIDS)) == 9
assert len(filter(lambda aa: aa.hydrophobicity == Hydrophobicity.HYDROPHILIC,
                  _AMINO_ACIDS)) == 7


def get_aa_for_letter(letter):
    matches = filter(lambda aa: aa.letter == letter, _AMINO_ACIDS)
    if len(matches) == 0:
        raise ValueError("'{}' is not an amino acid".format(letter))
    assert len(matches) == 1
    return matches[0]


def get_aa_for_code(code):
    matches = filter(lambda aa: aa.code == code, _AMINO_ACIDS)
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
