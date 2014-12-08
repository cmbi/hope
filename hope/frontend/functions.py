from bson.objectid import ObjectId

from hope.domain import aligner
from hope.domain.models import get_aa_for_letter
from hope.storage import storage


def blosum62(res1_letter, res2_letter):
    res1 = get_aa_for_letter(res1_letter)
    res2 = get_aa_for_letter(res2_letter)
    return aligner.blosum62(res1, res2)


# TODO: Some feature don't have a value field, but they have a score field. Is
#       that the one?
def residue_by_profile(type_, wildtype, features, profile_val):
    fs = get_features(type_, features)
    for f in fs:
        if f['mutant'] == wildtype.letter:
            continue
        if 'value' in f and f['value'] >= profile_val:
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


# TODO: What should happen if there are multiple matches?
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
