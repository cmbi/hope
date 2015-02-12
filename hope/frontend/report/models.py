from bson.objectid import ObjectId

from hope.domain.models import get_aa_for_letter
from hope.storage import storage


class Report(object):
    def __init__(self, report_id):
        self._report_id = report_id
        self._sequences = storage.find('sequences', {'report_id': report_id})

    def get_sequence(self, source):
        sequences = filter(lambda s: s['source'] == source, self._sequences)
        if len(sequences) == 0:
            return None
        elif len(sequences) > 1:
            raise Exception("Found more than one '{}' sequence".format(source))
        else:
            return sequences[0]


class Sequence(object):
    def __init__(self, sequence_id):
        sequence = storage.find_one('sequences', {'_id': ObjectId(sequence_id)})
        self._residues = map(lambda aa: Residue(aa), sequence['residues'])
        self._sequence_id = sequence_id

    def __len__(self):
        return len(self._residues)

    def get_residue(self, position):
        """
        Gets the residue at the given :param:`position`.

        This function triggers the loading of features that apply to this
        residue (within the context of the current job) from the database.
        """

        # User position is given, which is one-based. Adjust for zero-based
        # indexes.
        #
        # The mongo query doesn't need to adjust the position as the database
        # indexes are one-based.
        if position-1 < 0 or position-1 > len(self._residues) - 1:
            raise ValueError("Invalid position: {}".format(position))

        residue = self._residues[position-1]
        features = storage.find(
            'features',
            {
                'sequence_id': ObjectId(self._sequence_id),
                '$or': [
                    {'position': position},
                    {'beg': {'$lte': position}, 'end': {'$gte': position}},
                    {'pos_from': position}
                ]
            }
        )
        residue.features.extend(features)

        return residue


class Residue(object):
    def __init__(self, amino_acid_letter):
        self._amino_acid = get_aa_for_letter(amino_acid_letter)
        self._features = []

    @property
    def features(self):
        return self._features

    @property
    def amino_acid(self):
        return self._amino_acid

    def has_feature(self, type_):
        return any(map(lambda f: f['type_'] == type_, self._features))

    def get_feature(self, type_):
        features = filter(lambda f: f['type_'] == type_, self._features)
        if len(features) == 0:
            return None
        elif len(features) > 1:
            raise Exception("Found more than one '{}' feature".format(type_))
        else:
            return features[0]

    def get_features(self, type_):
        return filter(lambda f: f['type_'] == type_, self._features)
