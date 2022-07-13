import copy
import logging
from collections import namedtuple
from functools import reduce

from hope.services.ebi import emboss_needle


_log = logging.getLogger(__name__)
logging.propagate = False

_BLOSUM_ALIGNMENT_THRESHOLD = -2

_BLOSUM62 = {
    "CC":  9, "CS": -1, "CT": -1, "CP": -3, "CA":  0, "CG": -3, "CN": -3,
    "CD": -3, "CE": -4, "CQ": -3, "CH": -3, "CR": -3, "CK": -3, "CM": -1,
    "CI": -1, "CL": -1, "CV": -1, "CF": -2, "CY": -2, "CW": -2, "SC": -1,
    "SS":  4, "ST":  1, "SP": -1, "SA":  1, "SG":  0, "SN":  1, "SD":  0,
    "SE":  0, "SQ":  0, "SH": -1, "SR": -1, "SK":  0, "SM": -1, "SI": -2,
    "SL": -2, "SV": -2, "SF": -2, "SY": -2, "SW": -3, "TC": -1, "TS":  1,
    "TT":  4, "TP":  1, "TA": -1, "TG":  1, "TN":  0, "TD":  1, "TE":  0,
    "TQ":  0, "TH":  0, "TR": -1, "TK":  0, "TM": -1, "TI": -2, "TL": -2,
    "TV": -2, "TF": -2, "TY": -2, "TW": -3, "PC": -3, "PS": -1, "PT":  1,
    "PP":  7, "PA": -1, "PG": -2, "PN": -1, "PD": -1, "PE": -1, "PQ": -1,
    "PH": -2, "PR": -2, "PK": -1, "PM": -2, "PI": -3, "PL": -3, "PV": -2,
    "PF": -4, "PY": -3, "PW": -4, "AC":  0, "AS":  1, "AT": -1, "AP": -1,
    "AA":  4, "AG":  0, "AN": -1, "AD": -2, "AE": -1, "AQ": -1, "AH": -2,
    "AR": -1, "AK": -1, "AM": -1, "AI": -1, "AL": -1, "AV": -2, "AF": -2,
    "AY": -2, "AW": -3, "GC": -3, "GS":  0, "GT":  1, "GP": -2, "GA":  0,
    "GG":  6, "GN": -2, "GD": -1, "GE": -2, "GQ": -2, "GH": -2, "GR": -2,
    "GK": -2, "GM": -3, "GI": -4, "GL": -4, "GV":  0, "GF": -3, "GY": -3,
    "GW": -2, "NC": -3, "NS":  1, "NT":  0, "NP": -2, "NA": -2, "NG":  0,
    "NN":  6, "ND":  1, "NE":  0, "NQ":  0, "NH": -1, "NR":  0, "NK":  0,
    "NM": -2, "NI": -3, "NL": -3, "NV": -3, "NF": -3, "NY": -2, "NW": -4,
    "DC": -3, "DS":  0, "DT":  1, "DP": -1, "DA": -2, "DG": -1, "DN":  1,
    "DD":  6, "DE":  2, "DQ":  0, "DH": -1, "DR": -2, "DK": -1, "DM": -3,
    "DI": -3, "DL": -4, "DV": -3, "DF": -3, "DY": -3, "DW": -4, "EC": -4,
    "ES":  0, "ET":  0, "EP": -1, "EA": -1, "EG": -2, "EN":  0, "ED":  2,
    "EE":  5, "EQ":  2, "EH":  0, "ER":  0, "EK":  1, "EM": -2, "EI": -3,
    "EL": -3, "EV": -3, "EF": -3, "EY": -2, "EW": -3, "QC": -3, "QS":  0,
    "QT":  0, "QP": -1, "QA": -1, "QG": -2, "QN":  0, "QD":  0, "QE":  2,
    "QQ":  5, "QH":  0, "QR":  1, "QK":  1, "QM":  0, "QI": -3, "QL": -2,
    "QV": -2, "QF": -3, "QY": -1, "QW": -2, "HC": -3, "HS": -1, "HT":  0,
    "HP": -2, "HA": -2, "HG": -2, "HN":  1, "HD":  1, "HE":  0, "HQ":  0,
    "HH":  8, "HR":  0, "HK": -1, "HM": -2, "HI": -3, "HL": -3, "HV": -2,
    "HF": -1, "HY":  2, "HW": -2, "RC": -3, "RS": -1, "RT": -1, "RP": -2,
    "RA": -1, "RG": -2, "RN":  0, "RD": -2, "RE":  0, "RQ":  1, "RH":  0,
    "RR":  5, "RK":  2, "RM": -1, "RI": -3, "RL": -2, "RV": -3, "RF": -3,
    "RY": -2, "RW": -3, "KC": -3, "KS":  0, "KT":  0, "KP": -1, "KA": -1,
    "KG": -2, "KN":  0, "KD": -1, "KE":  1, "KQ":  1, "KH": -1, "KR":  2,
    "KK":  5, "KM": -1, "KI": -3, "KL": -2, "KV": -3, "KF": -3, "KY": -2,
    "KW": -3, "MC": -1, "MS": -1, "MT": -1, "MP": -2, "MA": -1, "MG": -3,
    "MN": -2, "MD": -3, "ME": -2, "MQ":  0, "MH": -2, "MR": -1, "MK": -1,
    "MM":  5, "MI":  1, "ML":  2, "MV": -2, "MF":  0, "MY": -1, "MW": -1,
    "IC": -1, "IS": -2, "IT": -2, "IP": -3, "IA": -1, "IG": -4, "IN": -3,
    "ID": -3, "IE": -3, "IQ": -3, "IH": -3, "IR": -3, "IK": -3, "IM":  1,
    "II":  4, "IL":  2, "IV":  1, "IF":  0, "IY": -1, "IW": -3, "LC": -1,
    "LS": -2, "LT": -2, "LP": -3, "LA": -1, "LG": -4, "LN": -3, "LD": -4,
    "LE": -3, "LQ": -2, "LH": -3, "LR": -2, "LK": -2, "LM":  2, "LI":  2,
    "LL":  4, "LV":  3, "LF":  0, "LY": -1, "LW": -2, "VC": -1, "VS": -2,
    "VT": -2, "VP": -2, "VA":  0, "VG": -3, "VN": -3, "VD": -3, "VE": -2,
    "VQ": -2, "VH": -3, "VR": -3, "VK": -2, "VM":  1, "VI":  3, "VL":  1,
    "VV":  4, "VF": -1, "VY": -1, "VW": -3, "FC": -2, "FS": -2, "FT": -2,
    "FP": -4, "FA": -2, "FG": -3, "FN": -3, "FD": -3, "FE": -3, "FQ": -3,
    "FH": -1, "FR": -3, "FK": -3, "FM":  0, "FI":  0, "FL":  0, "FV": -1,
    "FF":  6, "FY":  3, "FW":  1, "YC": -2, "YS": -2, "YT": -2, "YP": -3,
    "YA": -2, "YG": -3, "YN": -2, "YD": -3, "YE": -2, "YQ": -1, "YH":  2,
    "YR": -2, "YK": -2, "YM": -1, "YI": -1, "YL": -1, "YV": -1, "YF":  3,
    "YY":  7, "YW":  2, "WC": -2, "WS": -3, "WT": -3, "WP": -4, "WA": -3,
    "WG": -2, "WN": -4, "WD": -4, "WE": -3, "WQ": -2, "WH": -2, "WR": -3,
    "WK": -3, "WM": -1, "WI": -3, "WL": -2, "WV": -3, "WF":  1, "WY":  2,
    "WW":  11,
}


def align_features(user_sequence, source_sequence, source_features):
    """
    Aligns :param:`user_sequence` with :param:`source_sequence` so
    that :param:`source_features` can be mapped to :param:`user_sequence`.

    In laymans terms this functions copies features for residues in the
    alignment between the two sequences if and only if the residues are similar
    enough. When the features are copied, the start and end positions are
    updated to the values of the position in :param:`user_sequence`.

    When the features are copies, the module :mod:`copy` is used to ensure no
    link is maintained between the old values and the new: they are separate.
    The mongodb '_id' field is also deleted from the copy.

    :param user_sequence: the protein sequence given by the user.
    :param source_sequence: the sequence discovered by hope from a source such
                            as uniprot.
    :param source_features: features obtains by HOPE aligned with the
                            source_sequence.
    :returns: a list of features for the :param:`source_sequence` mapped
              to :param:`user_sequence`.
    """
    _log.debug("Src Seq: {}".format(source_sequence))
    _log.debug("Usr Seq: {}".format(user_sequence))

    assert len(user_sequence) > 0
    assert len(source_sequence) > 0

    alignment = emboss_needle.run(user_sequence, source_sequence)

    assert len(alignment['sequenceb']) == len(alignment['sequencea'])
    _log.debug("Usr Alignment: {}".format(alignment['sequencea']))
    _log.debug("Src Alignment: {}".format(alignment['sequenceb']))

    # Create alignment lookup table
    lt = _create_alignment_lookup(alignment['sequencea'],
                                  alignment['sequenceb'])
    aligned_features = []
    for feature in source_features:
        if 'position' in feature:
            # Point features map to a single residue. Copy the feature only if
            # the alignment is above the threshold, updating the position based
            # on the alignment.
            _log.debug("Processing point feature: {}".format(feature['type_']))
            feature_position = feature['position']
            if feature_position in lt and lt[feature_position].above_threshold:
                offset = lt[feature_position].user_sequence_pos - feature_position
                new_feature = copy.copy(feature)
                if '_id' in new_feature:
                    del new_feature['_id']
                new_feature['position'] += offset
                new_feature['source_position'] = feature['position']
                _log.debug("aligned point feature {}".format(new_feature))
                aligned_features.append(new_feature)
            else:
                _log.debug("Point feature not mapped to user " +
                           "sequence: {} {}".format(feature['type_'],
                                                    feature['position']))
        elif 'pos_from' in feature and 'pos_to' in feature:
            _log.debug("Processing contact feature: {}".format(
                feature['type_']))

            pos_from = feature['pos_from']
            pos_to = feature['pos_to']

            # A contact feature must always have a from position in the
            # alignment. The to position is optional. This allows contacts to
            # be included that begin in the protein but connect outside, e.g.
            # 2Z0Z.
            if pos_from in lt and lt[pos_from].above_threshold:
                from_offset = lt[pos_from].user_sequence_pos - pos_from
                new_feature = copy.copy(feature)
                if '_id' in new_feature:
                    del new_feature['_id']
                new_feature['pos_from'] += from_offset
                if pos_to in lt and lt[pos_to].above_threshold:
                    to_offset = lt[pos_to].user_sequence_pos - pos_to
                    new_feature['pos_to'] += to_offset
                else:
                    new_feature['pos_to'] = None
                new_feature['source_pos_from'] = feature['pos_from']
                new_feature['source_pos_to'] = feature['pos_to']

                aligned_features.append(new_feature)
            else:
                _log.debug("Contact feature not mapped to user " +
                           "sequence: {} {}-{}".format(feature['type_'],
                                                       feature['pos_from'],
                                                       feature['pos_to']))


        elif 'beg' in feature and 'end' in feature:
            assert feature['beg'] != 0 and feature['end'] != 0

            # Range features can be affected by the alignment such that some
            # residues in the feature are above the threshold and others aren't.
            #
            # Split feature into multuple instances such that only residues
            # above the threshold are given the feature, updating the position
            # based on the alignment.
            _log.debug("Processing range feature: {}".format(feature['type_']))
            if feature['end'] < feature['beg']:
                tmp = feature['end']
                feature['end'] = feature['beg']
                feature['beg'] = tmp
                _log.warning("Feature start and end are the wrong way around")

            # Create a list of pairs where each pair denotes a valid range for a
            # feature.
            #
            # e.g. [[11,11], [14,18]] results in two features, one with the
            # start and end equal to 11, and the second with start equal to 14
            # and end equals to 18.
            lu_user_ps = [v.user_sequence_pos for k, v in list(lt.items())
                          if k >= feature['beg'] and k <= feature['end']
                          and v.above_threshold]

            def squash(acc, p):
                if acc == []:
                    acc.append([p, p])
                    return acc
                if p == acc[-1][1] + 1:
                    acc[-1][1] = p
                else:
                    acc.append([p, p])
                return acc
            squashed_ps = reduce(lambda acc, p: squash(acc, p), lu_user_ps, [])

            # Create the features from the squashed positions
            for start_pos, end_pos in squashed_ps:
                new_feature = copy.copy(feature)
                if '_id' in new_feature:
                    del new_feature['_id']
                new_feature['beg'] = start_pos
                new_feature['end'] = end_pos
                new_feature['source_beg'] = feature['beg']
                new_feature['source_end'] = feature['end']
                aligned_features.append(new_feature)
        else:
            assert False

    _log.info("Aligned {} features".format(len(aligned_features)))
    return aligned_features


def get_aligned_position(user_sequence, source_sequences, user_position):
    _log.info("Getting aligned position")
    _log.debug("User Sequence: " + user_sequence)
    _log.debug("Source Sequences: " + str(source_sequences))
    _log.debug("User Position: " + str(user_position))

    best_chain_id = None
    best_position = None
    best_identity = 0.0
    for chain_id in source_sequences:
        if len(source_sequences[chain_id]) <= 0:
            continue

        alignment = emboss_needle.run(user_sequence, source_sequences[chain_id])
        assert len(alignment['sequencea']) == len(alignment['sequenceb'])
        _log.debug("source chain: {}".format(chain_id))
        _log.debug("User Sequence Alignment: {}".format(alignment['sequencea']))
        _log.debug("Source Sequence Alignment: {}".format(alignment['sequenceb']))

        identity = _get_percentage_identity(alignment['sequencea'],
                                            alignment['sequenceb'])
        if identity > best_identity:

            # Create alignment lookup table
            lt = _create_alignment_lookup(alignment['sequencea'],
                                          alignment['sequenceb'])

            _log.debug("determing best")

            for k, v in list(lt.items()):
                if v.user_sequence_pos == user_position:

                    best_chain_id = chain_id
                    best_position = k
                    best_identity = identity
                    break

            _log.debug("determined best {} {} {}".format(best_chain_id, best_position, best_identity))

    _log.debug("Returning aligned position {} {}".format(best_chain_id, best_position))
    return best_chain_id, best_position


def _get_percentage_identity(user_alignment, source_alignment):
    nid = 0
    nalign = 0
    for i in range(len(user_alignment)):
        if user_alignment[i].isalpha() and source_alignment[i].isalpha():
            nalign += 1
            if user_alignment[i].upper() == source_alignment[i].upper():
                nid += 1

    if nalign > 0:
        return (100.0 * nid) / nalign
    else:
        return 0.0


def _create_alignment_lookup(user_alignment, source_alignment):
    """
    Creates an alignment lookup table mapping positions in the user sequence to
    a position in the source sequence using the alignment result.

    The resulting dict has the following structure:

        * key: position in the source sequence
        * value: an instance of AlignmentMap

    The AlignmentMap namedtuple has two attributes:

        * user_sequence_pos: the position in the user sequence
        * is_above_threshold: whether or not the alignment from the position in
                              the source sequence to the position in the user
                              sequence is above the alignment threshold.

    The resulting lookup table is one-based, meaning that there is never an
    entry at index 0. This matches the features which also begin at position 1.

    Moreover, if the residue in the source alignment isn't present in the user
    alignment, no entry exists in the lookup table at that position.
    """
    _log.debug("Creating alignment lookup table")

    user_alignment = user_alignment.upper()
    source_alignment = source_alignment.upper()
    assert len(user_alignment) == len(source_alignment)

    AlignmentMap = namedtuple('AlignmentMap',
                              'user_sequence_pos above_threshold')
    usr_pos = 1
    src_pos = 1
    lt = {}
    for pos in range(0, len(user_alignment)):
        if user_alignment[pos].isalpha() and source_alignment[pos].isalpha():
            blosum_value = blosum62(user_alignment[pos], source_alignment[pos])
            lt[src_pos] = AlignmentMap(
                usr_pos, blosum_value >= _BLOSUM_ALIGNMENT_THRESHOLD)

        if user_alignment[pos].isalpha():
            usr_pos += 1

        if source_alignment[pos].isalpha():
            src_pos += 1

    _log.debug("Finished alignment lookup table")
    return lt


def blosum62(res1, res2):
    # The default BLOSUM62 matrix does not contain values for non-standard
    # amino acids Convert pyrrolysine(O) into Lysine(K) and Selenocysteine(U)
    # into Cysteine(C)
    if res1 == 'O':
        res1 = 'K'
    elif res1 == 'U':
        res1 = 'C'

    if res2 == 'O':
        res2 = 'K'
    elif res2 == 'U':
        res2 = 'C'

    # If either of the two residues is an X it's unknown and we cannot
    # determine the match, return -5
    if res1 == 'X' or res2 == 'X':
        return -5

    # Lookup in blosum matrix
    return _BLOSUM62[res1 + res2]
