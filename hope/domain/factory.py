import datetime
import logging


__all__ = ['make_point_feature', 'make_range_feature', 'make_contact_feature',
           'make_report', 'make_sequence']

_log = logging.getLogger(__name__)


def make_report(sequence, position, mutant):
    report = {
        'sequence': sequence,
        'position': position,
        'mutant': mutant,
        'best_blast_pdb': None,
        'best_blast_su': None,
        'stills': [],
        'movies': [],
        'tasks': [
            {"name": "blast_pdb", "id": None},
            {"name": "blast_swissprot_uniprot", "id": None},
            {"name": "get_reprof_features", "id": None},
            {"name": "get_esp_features", "id": None},
            {"name": "get_interpro_features", "id": None},
            {"name": "get_pisa_features", "id": None},
            {"name": "get_structure_features", "id": None},
            {"name": "get_uniprot_features", "id": None},
            {"name": "get_hssp_features", "id": None},
            {"name": "create_stills", "id": None},
            {"name": "create_movies", "id": None}],
        'created_on': datetime.datetime.utcnow()
    }
    return report


def make_sequence(accession_code, residues, source):
    return {
        'accession_code': accession_code,
        'residues': residues,
        'source': source,
    }


def make_point_feature(type_, source, position):
    feature = _make_feature(type_, source)
    if feature is None:
        return None
    assert position > 0
    feature['position'] = position

    _log.debug("Making range feature for '{}' at {}".format(type_, position))

    return feature


def make_range_feature(type_, source, beg, end):
    feature = _make_feature(type_, source)
    if feature is None:
        return None
    assert beg > 0
    feature['beg'] = beg
    feature['end'] = end

    _log.debug("Making range feature for '{}' at {} to {}".format(
        type_, beg, end))

    return feature


def make_contact_feature(type_, source, pos_from, pos_to):
    feature = _make_feature(type_, source)
    if feature is None:
        return None
    assert pos_from > 0
    assert pos_to > 0
    assert pos_from != pos_to

    feature['pos_from'] = pos_from
    feature['pos_to'] = pos_to

    _log.debug("Making contact feature for '{}' from {} to {}".format(
        type_, pos_from, pos_to))

    return feature


def _make_feature(type_, source):
    if type_ in _TYPE_SYNONYMS:
        type_ = _TYPE_SYNONYMS[type_]

    if type_ in _IGNORED_TYPES:
        _log.debug("'{}' is in the ignore list".format(type_))
        return None

    if type_ not in _TYPE_CLASS_LOOKUP:
        raise ValueError("Unrecognised type '{}' unrecognised".format(type_))

    class_ = _TYPE_CLASS_LOOKUP[type_]

    return dict(source=source, class_=class_, type_=type_)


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
