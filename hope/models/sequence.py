class Sequence(object):
    def __init__(self, accession_code, source, residues):
        self._accession_code = accession_code
        self._source = source
        self._residues = residues
        self._features = []

    @property
    def residues(self):
        return self._residues

    # TODO: optimise using a lookup table
    def find_features(self, position, feature_type):
        hits = []
        for feature in self._features:
            if not feature.feature_type == feature_type:
                continue
            if not feature.is_at_position(position):
                continue
            hits.append(feature)
        return hits

    def add_feature(self, feature):
        self._features.append(feature)

    def add_features(self, features):
        self._features.extend(features)

