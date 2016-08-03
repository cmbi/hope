import logging

from hope.domain import aligner
from hope.domain.models import Charge


_log = logging.getLogger(__name__)


# TODO: Integrate into new reporting properly


def blosum62(res1_letter, res2_letter):
    if res1_letter is None or res2_letter is None:
        return None
    return aligner.blosum62(res1_letter, res2_letter)


def residue_by_profile(wildtype, features, profile_val):
    for f in features:
        if f.metadata['mutant'] == wildtype.letter:
            continue
        if f.metadata['score'] >= profile_val:
            return f.metadata['mutant']
    return None


def residue_by_blosum62(type_, wildtype, features, blosum62_val):
    fs = get_features(type_, features)
    for f in fs:
        if f.metadata['mutant'] == wildtype.letter or \
           f.metadata['mutant'] == 'U' or \
           f.metadata['mutant'] == 'O':
            continue
        score = blosum62(f.metadata['mutant'], wildtype.letter)
        if score > blosum62_val:
            return True
    return False


def get_features(type_, features):
    features = filter(lambda f: f.feature_type == type_, features)
    return features


def is_charge_positive(charge):
    return charge == Charge.POSITIVE


def is_charge_negative(charge):
    return charge == Charge.NEGATIVE


def is_charge_neutral(charge):
    return charge == Charge.NEUTRAL
