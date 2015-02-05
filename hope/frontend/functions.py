import logging

from bson.objectid import ObjectId

from hope.domain import aligner
from hope.domain.models import get_aa_for_letter
from hope.storage import storage


_log = logging.getLogger(__name__)


def blosum62(res1_letter, res2_letter):
    res1 = get_aa_for_letter(res1_letter)
    res2 = get_aa_for_letter(res2_letter)
    return aligner.blosum62(res1, res2)


def get_residue_function(domain_fts):
    interpro_domains = set(
        reduce(lambda acc, gac: acc.extend(gac['go_ac_codes']), domain_fts, []))

    result = {}
    for ip in interpro_domains:
        go_terms = ip['go_terms']
        go_terms.extend(reduce(
            lambda acc, gt: acc.extend(gt['interesting_parents']),
            go_terms, []))

        for gt in go_terms:
            category = 'unknown'
            if 'activity' in gt['name']:
                category = 'activity'
            elif 'regulator' in gt['name']:
                category = 'regulator'
            elif 'inhibitor' in gt['name']:
                category = 'inhibitor'
            elif 'binding' in gt['name']:
                category = 'binding'
            result[ip] = category
    return result


def get_touched_domains(spatial_fts, domain_fts):
    touched_domains = []
    for spatial_ft in spatial_fts:
        pos_to = spatial_ft['pos_to']
        touched_domains = filter(
            lambda f: pos_to >= f['beg'] and pos_to <= f['end'], domain_fts)

    # Remove duplicates from touched domains.
    touched_domains = list(set(touched_domains))
    _log.debug("Found {} unique contacted domains".format(len(touched_domains)))

    result = {}
    for td in touched_domains:
        go_terms = td['go_terms']
        go_terms.extend(reduce(
            lambda acc, gt: acc.extend(gt['interesting_parents']),
            go_terms, []))

        for gt in go_terms:
            category = 'unknown'
            if 'activity' in gt['name']:
                category = 'activity'
            elif 'regulator' in gt['name']:
                category = 'regulator'
            elif 'inhibitor' in gt['name']:
                category = 'inhibitor'
            elif 'binding' in gt['name']:
                category = 'binding'
            result[td] = category
    return result


def residue_by_profile(type_, wildtype, features, profile_val):
    fs = get_features(type_, features)
    for f in fs:
        if f['mutant'] == wildtype.letter:
            continue
        if f['score'] >= profile_val:
            return f['mutant']
    return None


def residue_by_blosum62(type_, wildtype, features, blosum62_val):
    fs = get_features(type_, features)
    for f in fs:
        if f['mutant'] == wildtype.letter or \
           f['mutant'] == 'U' or \
           f['mutant'] == 'O':
            continue
        score = blosum62(f['mutant'], wildtype.letter)
        if score > blosum62_val:
            return True
    return False


def get_feature(type_, features):
    features = filter(lambda f: f['type_'] == type_, features)

    if len(features) == 0:
        return None
    else:
        return features[0]


def get_feature_mutant(type_, mutant, features):
    features = filter(lambda f: f['type_'] == type_ and f['mutant'] == mutant,
                      features)

    if len(features) == 0:
        return None
    else:
        return features[0]


def get_features(type_, features):
    features = filter(lambda f: f['type_'] == type_, features)
    return features


def get_num_transmem_helices(report_id):
    s = storage.find_one('sequences', {'report_id': ObjectId(report_id),
                                       'source': 'user'})
    num = storage.find('features', {'sequence_id': s['_id'],
                                    'type_': 'TRANSMEM'}).count()
    return num


def is_buried(wildtype_aa, features):
    # TODO: It's odd passing features to this function. It checks if the residue
    # is buried inside the protein. All these report functions need organising.

    # Retrieve the accessibility data from PISA
    pao_features = get_features('PDB_ACCESS_CHAINONLY', features)

    if len(pao_features) != 0:
        # I'm not sure how many there should be. I'm assuming only one. Add a
        # log message to find out.
        if len(pao_features) > 1:
            _log.warn("Found {} PDB_ACCESS_CHAINONLY features.")
        accessibility = pao_features[0]['score']

        if wildtype_aa.code in ['Ala', 'Gly']:
            return accessibility <= 4.5
        elif wildtype_aa.code in ['Cys', 'Ser']:
            return accessibility <= 6.5
        elif wildtype_aa.code in ['Pro', 'Val']:
            return accessibility <= 7.0
        elif wildtype_aa.code in ['Thr']:
            return accessibility <= 7.5
        elif wildtype_aa.code in ['Asn', 'Asp']:
            return accessibility <= 8.0
        elif wildtype_aa.code in ['Ile', 'Leu', 'Met']:
            return accessibility <= 9.0
        elif wildtype_aa.code in ['His', 'Lys', 'Arg']:
            return accessibility <= 10.0
        elif wildtype_aa.code in ['Gln', 'Glu']:
            return accessibility <= 11.0
        elif wildtype_aa.code in ['Tyr', 'Phe']:
            return accessibility <= 12.0
        elif wildtype_aa.code in ['Trp']:
            return accessibility <= 15.0
        else:
            assert False

    # Retrieve the accessibility data
    sa_features = get_features('SOLVENT_ACCESS', features)
    if len(sa_features) == 0:
        return None

    # I'm not sure how many there should be. I'm assuming only one. Add a
    # log message to find out.
    if len(sa_features) > 1:
        _log.warn("Found {} SOLVENT_ACCESS features.")
    accessibility = sa_features[0]['score']

    if sa_features[0].source == 'whatif':
        # If the accessibility is less then 25 square Angstrom (WhatIf scale)
        # the residue is buried
        return accessibility <= 25.0
    elif sa_features[0].source == 'reprof':
        # If the accessibility is less then 50 on the DAS scale the residue is
        # buried
        return accessibility <= 50.0
    else:
        return None
