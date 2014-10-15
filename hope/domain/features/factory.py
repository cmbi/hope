import logging


__all__ = ['make_factory', 'make_feature']

_log = logging.getLogger(__name__)

# TODO: Why is there this strange concept of ignored types? Why is the client
#       trying to make them anyway?


def make_feature(self, type_, *args, **kwargs):
    _log.info("Making feature for '{}'".format(type_))
    if type_ in _IGNORED_TYPES:
        _log.info("'{}' is in the ignore list".format(type_))
        return None

    factory = make_factory(type_)
    feature = factory.make_feature(*args, **kwargs)
    return feature


def make_factory(type_):
    _log.info("Making factory")

    if type_ in _TYPE_SYNONYMS:
        type_ = _TYPE_SYNONYMS[type_]

    if type_ not in _TYPE_FN_LOOKUP:
        raise ValueError('Type "{}" unrecognised'.format(type_))
    return _TYPE_FN_LOOKUP[type_]


def _make_contact_feature(*args, **kwargs):
    _log.info("Making contact feature")
    raise NotImplementedError


def _make_domain_feature(*args, **kwargs):
    _log.info("Making domain feature")
    raise NotImplementedError


def _make_fixed_feature(*args, **kwargs):
    _log.info("Making fixed feature")
    raise NotImplementedError


def _make_variable_feature(*args, **kwargs):
    _log.info("Making variable feature")
    raise NotImplementedError


def _make_variant_feature(*args, **kwargs):
    _log.info("Making variant feature")
    raise NotImplementedError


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

_TYPE_FN_LOOKUP = {
    # contacts
    'BACKBONE_HYDROGEN_BOND': _make_contact_feature,
    'BINDING': _make_contact_feature,
    'CA_BIND': _make_contact_feature,
    'CROSSLNK': _make_contact_feature,
    'CYSTEINE_METAL_CONTACT': _make_contact_feature,
    'DISULFID': _make_contact_feature,
    'DNA_BIND': _make_contact_feature,
    'HYDROGEN_BOND': _make_contact_feature,
    'LIGAND': _make_contact_feature,
    'LIPID': _make_contact_feature,
    'METAL': _make_contact_feature,
    'MULTIMER': _make_contact_feature,
    'NP_BIND': _make_contact_feature,
    'PROTEIN_NUCLEIC': _make_contact_feature,
    'SALT_BRIDGE': _make_contact_feature,
    'SITE': _make_contact_feature,
    'SPATIAL': _make_contact_feature,

    # fixed
    'ACT_SITE': _make_fixed_feature,
    'GLY_SITE': _make_fixed_feature,
    'HELIX': _make_fixed_feature,
    'INTRAMEM': _make_fixed_feature,
    'PHOSPHORYLATION': _make_fixed_feature,
    'SIGNAL': _make_fixed_feature,
    'STRAND': _make_fixed_feature,
    'TRANSMEM': _make_fixed_feature,
    'TURN': _make_fixed_feature,
    'ZN_FING': _make_fixed_feature,

    # variable
    'DOMAIN': _make_variable_feature,
    'MOD_RES': _make_variable_feature,
    'MOTIF': _make_variable_feature,
    'PDB_ACCESS_CHAINONLY': _make_variable_feature,
    'PDB_ASIS_RESIDUECONTACTS': _make_variable_feature,
    'PDB_SYMM_RESIDUECONTACTS': _make_variable_feature,
    'PHI': _make_variable_feature,
    'PISA_ACCESS_ASSEMBLY': _make_variable_feature,
    'PISA_ASIS_RESIDUECONTACTS': _make_variable_feature,
    'PROFILE_HSSP': _make_variable_feature,
    'PROLINE_MUTATION': _make_variable_feature,
    'PSI': _make_variable_feature,
    'REGION': _make_variable_feature,
    'REPEAT': _make_variable_feature,
    'SOLVENT_ACCESS': _make_variable_feature,
    'TOPO_DOM': _make_variable_feature,
    'TRANSIT_PEPTIDE': _make_variable_feature,
    'UNSURE_RESIDUE': _make_variable_feature,

    # variant
    'ESP_VARIANT': _make_variant_feature,
    'EXPASY_VARIANT': _make_variant_feature,
    'MUTAGEN': _make_variant_feature,
    'SEQUENCE_CONFLICT': _make_variant_feature,
    'SEQUENCE_VARIANT': _make_variant_feature,
    'SPLICE_VARIANT': _make_variant_feature,

    # domain
    'INTERPRO': _make_domain_feature,
}
