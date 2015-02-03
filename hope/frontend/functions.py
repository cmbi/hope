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
