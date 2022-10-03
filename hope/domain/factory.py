import datetime
import logging


__all__ = ['make_point_feature', 'make_range_feature', 'make_contact_feature',
           'make_report', 'make_sequence']

_log = logging.getLogger(__name__)


def make_report(user_sequence, user_position, mutant, pdb_ac, uniprot_ac, modeling_method, ip_address):

    if user_position < 1 or user_position > len(user_sequence):
        raise ValueError("position {} is out of range 1-{}"
                         .format(user_position, len(user_sequence)))

    structure = None
    if pdb_ac is not None:
        structure = {'ac_code': pdb_ac, 'chain': None, 'user_submitted': True}

    best_blast_su = None
    if uniprot_ac is not None:
        best_blast_su = {'id': uniprot_ac, 'user_submitted': True}

    report = {
        'client_ip': ip_address,
        'sequence': user_sequence,
        'position': user_position,
        'mutant': mutant,
        'modeling_method': modeling_method,
        'structure': structure,
        'model': None,
        'best_blast_su': best_blast_su,
        'stills': [],
        'movies': [],
        'tasks': [
            {"name": "blast_pdb", "id": None},
            {"name": "blast_swissprot_uniprot", "id": None},
            {"name": "get_reprof_features", "id": None},
            {"name": "get_esp_features", "id": None},
            {"name": "get_interpro_features", "id": None},
            {"name": "get_pisa_features", "id": None},
            {"name": "get_kmad_features", "id": None},
            {"name": "get_structure_features", "id": None},
            {"name": "get_uniprot_features", "id": None},
            {"name": "get_dbnsfp_features", "id": None},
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


def make_point_feature(type_, source, source_position):
    feature = _make_feature(type_, source)
    if feature is None:
        return None
    assert source_position > 0
    feature['position'] = source_position

    _log.debug("Making point feature for '{}' at {}".format(type_, source_position))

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
    _log.debug("Making contact feature for '{}' from {} to {}".format(
        type_, pos_from, pos_to))

    feature = _make_feature(type_, source)
    if feature is None:
        return None
    assert pos_from > 0
    assert pos_to > 0

    feature['pos_from'] = pos_from
    feature['pos_to'] = pos_to

    return feature


def _make_feature(type_, source):
    if type_ in _TYPE_SYNONYMS:
        type_ = _TYPE_SYNONYMS[type_]

    if type_ in _IGNORED_TYPES:
        _log.debug("'{}' is in the ignore list".format(type_))
        return None

    return dict(source=source, type_=type_)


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
