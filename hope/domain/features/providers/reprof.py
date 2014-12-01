import logging

from hope.domain.factory import make_point_feature
from hope.services.reprof import reprof


_log = logging.getLogger(__name__)


class ReprofFeatureProvider(object):
    def get_features(self, sequence):
        _log.info("Getting features from reprof")
        assert sequence is not None

        residues = reprof.get(sequence, 'an_id')

        features = []
        features.extend(map(self._make_pbie_feature, residues))
        features.extend(map(self._make_phel_feature, residues))

        features = filter(lambda f: f is not None, features)

        assert None not in features

        return features

    def _make_pbie_feature(self, res):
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

    def _make_phel_feature(self, res):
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
