class FeatureFactory(object):
    @staticmethod
    def make_feature(feature):
        feature_type = feature['type_']
        source = feature['source']

        if 'position' in feature:
            f = PointFeature(feature_type, source, feature['position'])
        elif 'beg' in feature and 'end' in feature:
            f = RangeFeature(feature_type, source, feature['beg'], feature['end'])
        elif 'pos_from' in feature and 'pos_to' in feature:
            f = ContactFeature(feature_type, source, feature['pos_from'], feature['pos_to'])
        else:
            assert False

        for k, v in feature.iteritems():
            f.add_metadata(k, v)
        return f


# TODO: This is an ABC
# TODO: Need to figure this part out.
class Feature(object):
    def __init__(self, feature_type, source):
        self._feature_type = feature_type
        self._source = source
        self._metadata = {}

    @property
    def source(self):
        return self._source

    @property
    def feature_type(self):
        return self._feature_type

    @property
    def metadata(self):
        return self._metadata

    # TODO: Give this class a dict interface?
    def add_metadata(self, key, value):
        self._metadata[key] = value

    def is_at_position(self, position):
        raise NotImplemented


class PointFeature(Feature):
    def __init__(self, feature_type, source, position):
        super(self.__class__, self).__init__(feature_type, source)
        self._position = position

    @property
    def position(self):
        return self._position

    def is_at_position(self, position):
        return self._position == position


class ContactFeature(Feature):
    def __init__(self, feature_type, source, pos_from, pos_to):
        super(self.__class__, self).__init__(feature_type, source)
        self._pos_from = pos_from
        self._pos_to = pos_to

    @property
    def pos_from(self):
        return self._pos_from

    @property
    def pos_to(self):
        return self._pos_to

    def is_at_position(self, position):
        return self._pos_from == position or self._pos_to == position


class RangeFeature(Feature):
    def __init__(self, feature_type, source, pos_beg, pos_end):
        super(self.__class__, self).__init__(feature_type, source)
        self._pos_beg = pos_beg
        self._pos_end = pos_end

    @property
    def pos_beg(self):
        return self._pos_beg

    @property
    def pos_end(self):
        return self._pos_end

    def is_at_position(self, position):
        return self._pos_beg <= position and position <= self._pos_end
