import logging

from hope.domain.features.types import Feature


__all__ = ['make_feature']

_log = logging.getLogger(__name__)


def make_feature(type_, start, end, source, note=None, properties={}):
    if type_ in _TYPE_SYNONYMS:
        type_ = _TYPE_SYNONYMS[type_]

    if type_ in _IGNORED_TYPES:
        _log.debug("'{}' is in the ignore list".format(type_))
        return None
    _log.debug("Making feature for '{}'".format(type_))

    if type_ not in _TYPE_CLASS_LOOKUP:
        raise ValueError('Type "{}" unrecognised'.format(type_))

    class_ = _TYPE_CLASS_LOOKUP[type_]

    # TODO: Are start and end good names? It implies a range, but that isn't
    #       always the case (e.g. hydrogen bond)
    assert start > 0
    assert end > 0

    feature = Feature(type_, class_, start, end, source, note, properties)
    return feature


_IGNORED_TYPES = [
    'C-REGION',
    'CHAIN',
    'COILED_COIL_REGION',
    'COMPOSITIONALLY_BIASED_REGION',
    'CYTOPLASMIC',
    'H-REGION',
    'INITIATOR_METHIONINE',
    'LOOP',
    'N-REGION',
    'NON-CYTOPLASMIC',
    'NON_CONSECUTIVE_RESIDUES',
    'NON_STD',
    'NON_TERMINAL_RESIDUE',
    'OMEGA',
    'PEPTIDE',
    'VARIABILITY_HSSP',
]

_TYPE_SYNONYMS = {
    'ACTIVE_SITE': 'ACT_SITE',
    'BINDING_SITE': 'BINDING',
    'CALCIUM_BINDING_REGION': 'CA_BIND',
    'COIL': 'TURN',
    'CROSS_LINK': 'CROSSLNK',
    'DISULFIDE_BOND': 'DISULFID',
    'DNA_BINDING_REGION': 'DNA_BIND',
    'GLYCOSYLATION_SITE': 'GLY_SITE',
    'INTRAMEMBRANE_REGION': 'INTRAMEM',
    'LIPID_MOIETY_BINDING_REGION': 'LIPID',
    'METAL_ION_BINDING_SITE': 'METAL',
    'MODIFIED_RESIDUE': 'MOD_RES',
    'MUTAGENESIS_SITE': 'MUTAGEN',
    'NON_STANDARD_AMINO_ACID': 'NON_STD',
    'NUCLEOTIDE_PHOSPHATE_BINDING_REGION': 'NP_BIND',
    'PROPEPTIDE': 'SIGNAL',
    'REGION_OF_INTEREST': 'REGION',
    'SHEET': 'STRAND',
    'SHORT_SEQUENCE_MOTIF': 'MOTIF',
    'SIGNAL_PEPTIDE': 'SIGNAL',
    'TOPOLOGICAL_DOMAIN': 'TOPO_DOM',
    'TRANSMEMBRANE_REGION': 'TRANSMEM',
    'ZINC_FINGER_REGION': 'ZN_FING',
}

_TYPE_CLASS_LOOKUP = {
    # contacts
    'BACKBONE_HYDROGEN_BOND': 'contact',
    'BINDING': 'contact',
    'CA_BIND': 'contact',
    'CROSSLNK': 'contact',
    'CYSTEINE_METAL_CONTACT': 'contact',
    'DISULFID': 'contact',
    'DNA_BIND': 'contact',
    'HYDROGEN_BOND': 'contact',
    'LIGAND': 'contact',
    'LIPID': 'contact',
    'METAL': 'contact',
    'MULTIMER': 'contact',
    'NP_BIND': 'contact',
    'PROTEIN_NUCLEIC': 'contact',
    'SALT_BRIDGE': 'contact',
    'SITE': 'contact',
    'SPATIAL': 'contact',

    # fixed
    'ACT_SITE': 'fixed',
    'BURIED': 'fixed',
    'EXPOSED': 'fixed',
    'GLY_SITE': 'fixed',
    'HELIX': 'fixed',
    'INTRAMEM': 'fixed',
    'PHOSPHORYLATION': 'fixed',
    'SIGNAL': 'fixed',
    'STRAND': 'fixed',
    'TRANSMEM': 'fixed',
    'TURN': 'fixed',
    'ZN_FING': 'fixed',

    # variable
    'DOMAIN': 'variable',
    'MOD_RES': 'variable',
    'MOTIF': 'variable',
    'PDB_ACCESS_CHAINONLY': 'variable',
    'PDB_ASIS_RESIDUECONTACTS': 'variable',
    'PDB_SYMM_RESIDUECONTACTS': 'variable',
    'PHI': 'variable',
    'PISA_ACCESS_ASSEMBLY': 'variable',
    'PISA_ASIS_RESIDUECONTACTS': 'variable',
    'PROFILE_HSSP': 'variable',
    'PROLINE_MUTATION': 'variable',
    'PSI': 'variable',
    'REGION': 'variable',
    'REPEAT': 'variable',
    'SOLVENT_ACCESS': 'variable',
    'TOPO_DOM': 'variable',
    'TRANSIT_PEPTIDE': 'variable',
    'UNSURE_RESIDUE': 'variable',

    # variant
    'ESP_VARIANT': 'variant',
    'EXPASY_VARIANT': 'variant',
    'MUTAGEN': 'variant',
    'SEQUENCE_CONFLICT': 'variant',
    'SEQUENCE_VARIANT': 'variant',
    'SPLICE_VARIANT': 'variant',

    # domain
    'INTERPRO': 'domain',
}
