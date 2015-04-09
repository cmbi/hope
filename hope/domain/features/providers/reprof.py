import logging
from itertools import groupby

from hope.domain.factory import make_point_feature, make_range_feature
from hope.services.reprof import reprof


_log = logging.getLogger(__name__)


class ReprofFeatureProvider(object):
    @staticmethod
    def get_features(sequence):
        _log.info("Getting features from reprof")
        assert sequence is not None

        residues = reprof.get(sequence, 'an_id')

        features = []
        features.extend(map(ReprofFeatureProvider._make_pbie_feature, residues))

        # Group the residues by secondary structure type. The residues must not
        # be sorted first.
        grouped_rvs = groupby(residues, lambda rv: rv['PHEL'])

        # Create a feature for each group
        for group_rv in grouped_rvs:
            group = list(group_rv[1])
            beg_res = min(group, key=lambda g: g['No'])
            end_res = max(group, key=lambda g: g['No'])
            beg = beg_res['No']
            end = end_res['No']

            if group_rv[0] == 'H':
                feature = make_range_feature('HELIX', 'reprof', beg, end)
            elif group_rv[0] == 'E':
                feature = make_range_feature('STRAND', 'reprof', beg, end)
            elif group_rv[0] == 'L':
                feature = make_range_feature('TURN', 'reprof', beg, end)
            else:
                raise Exception(("Unexpected PHEL value '{}' in reprof " +
                                 "data").format(group_rv[0]))
            features.append(feature)

        features = filter(lambda f: f is not None, features)

        assert None not in features

        return features

    @staticmethod
    def _make_pbie_feature(res):
        if res['Pbie'] == 'e':
            type_ = 'EXPOSED'
        elif res['Pbie'] == 'b':
            type_ = 'BURIED'
        elif res['Pbie'] == 'i':
            return None
        else:
            raise Exception("Unexpected Pbie value '{}' in reprof data".format(
                res['Pbie']))
        return make_point_feature(type_, 'reprof', res['No'])

    @staticmethod
    def _make_phel_feature(res):
        if res['PHEL'] == 'H':
            type_ = 'HELIX'
        elif res['PHEL'] == 'L':
            type_ = 'TURN'
        elif res['PHEL'] == 'E':
            type_ = 'STRAND'
        else:
            raise Exception("Unexpected PHEL value '{}' in reprof data".format(
                res['PHEL']))
        return make_point_feature(type_, 'reprof', res['No'])
