import itertools
import os
import logging

from bson.objectid import ObjectId

from hope.models import AminoAcid
from hope.storage import storage


_log = logging.getLogger(__name__)


class Report(object):
    def __init__(self, report_id):
        self._report_id = report_id
        self._report = storage.find_one('reports',
                                        {'_id': ObjectId(report_id)})
        self._mutant = AminoAcid.make_from_letter(self._report['mutant'])
        self._user_position = self._report['position']
        self._wildtype = AminoAcid.make_from_letter(
            self._report['sequence'][self._user_position - 1])

        if 'modeling_method' in self._report:
            self._modeling_method = self._report['modeling_method']
        else:
            self._modeling_method = "original"

    @property
    def modeling_method(self):
        return self._modeling_method

    @property
    def mutant(self):
        return self._mutant

    @property
    def user_position(self):
        return self._user_position

    @property
    def wildtype(self):
        return self._wildtype

    def get_id(self):
        return self._report_id

    def get_sequence(self, source):
        _log.info("Getting '{}' sequence".format(source))

        sequences = storage.find(
            'sequences', {'report_id': ObjectId(self._report_id),
                          'source': source})

        if len(sequences) == 0:
            return None
        if len(sequences) > 1:
            raise Exception("Found more than one '{}' sequence".format(source))
        return Sequence(sequences[0]['_id'])

    def get_stills(self):
        stills = {
            still.rsplit('_')[-1]: os.path.join(
                os.path.basename(os.path.dirname(still)),
                os.path.basename(still))
            for still in self._report['stills']}
        return stills

    def get_movies(self):
        movies = {
            movie.rsplit('_')[-1]: os.path.join(
                os.path.basename(os.path.dirname(movie)),
                os.path.basename(movie))
            for movie in self._report['movies']}
        return movies


class Sequence(object):
    def __init__(self, sequence_id):
        self._id = sequence_id
        sequence = storage.find_one('sequences', {'_id': ObjectId(sequence_id)})
        self._residues = list(
            map(lambda aa, pos: Residue(aa, pos, self),
                sequence['residues'],
                list(range(1, len(sequence['residues']) + 1))))

    def __len__(self):
        return len(self._residues)

    @property
    def id(self):
        return self._id

    def get_residue(self, position):
        """
        Gets the residue at the given :param:`position`.
        """
        _log.info("Getting residue at position {}".format(position))

        # User position is given, which is one-based. Adjust for zero-based
        # indexes.
        if not position or \
           position - 1 < 0 or position - 1 > len(self._residues) - 1:
            raise ValueError("Invalid position: {}".format(position))

        residue = self._residues[position-1]

        return residue

    def get_disorder_percentage(self):
        """
        Gets the percentage of disordered residues.
        """
        query = {
            'type_': 'DISORDER',
            'sequence_id': ObjectId(self._id)
        }
        # get number of diosrdered residues
        dis_num = len(storage.find('features', query))
        return 100*(float(dis_num) / self.__len__())


class Residue(object):
    def __init__(self, amino_acid_letter, position, sequence):
        """
        This function triggers the loading of features that apply to this
        residue (within the context of the current job) from the database.
        """
        self._amino_acid = AminoAcid.make_from_letter(amino_acid_letter)
        self._features = None
        self._position = position
        self._sequence = sequence

    @property
    def features(self):
        if self._features is None:
            self._load_features()
        return self._features

    @property
    def amino_acid(self):
        return self._amino_acid

    def has_feature(self, type_):
        return any([f['type_'] == type_ for f in self.features])

    def get_feature(self, type_):
        _log.info("Getting '{}' feature".format(type_))

        features = [f for f in self.features if f['type_'] == type_]

        if len(features) == 0:
            return None
        elif len(features) > 1:
            raise Exception("Found more than one '{}' feature".format(type_))
        else:
            return features[0]

    def get_features(self, type_):
        _log.info("Getting '{}' features".format(type_))

        return [f for f in self.features if f['type_'] == type_]

    def get_adjacent_feature(self, type_):
        _log.info("Getting adjacent '{}' feature".format(type_))

        try:
            residue_l = self._sequence.get_residue(self._position-1)
        except ValueError:
            residue_l = None

        try:
            residue_r = self._sequence.get_residue(self._position+1)
        except ValueError:
            residue_r = None

        features = []
        if residue_l:
            features_l = residue_l.get_feature(type_)
            if features_l:
                features.append(features_l)
        if residue_r:
            features_r = residue_r.get_feature(type_)
            if features_r:
                features.append(residue_r.get_feature(type_))

        if len(features) == 0:
            return None
        elif len(features) > 1:
            raise Exception("Found more than one '{}' feature".format(type_))
        else:
            return features[0]

    def get_adjacent_features(self, type_):
        _log.info("Getting adjacent '{}' features".format(type_))

        try:
            residue_l = self._sequence.get_residue(self._position-1)
        except ValueError:
            residue_l = None

        try:
            residue_r = self._sequence.get_residue(self._position+1)
        except ValueError:
            residue_r = None

        features = []
        if residue_l:
            features.extend(residue_l.get_features(type_))
        if residue_r:
            features.extend(residue_r.get_features(type_))

        return features

    def get_function(self):
        domains = self.get_features("INTERPRO")

        function = 'unknown'
        if len(domains) > 0:
            # Check domain function from GO terms
            # Gather all direct GO annotations and GO-parents for this residue.
            go_annotations = []
            for domain in domains:
                go_annotations.extend(domain['go_terms'])
                for term in domain['go_terms']:
                    go_annotations.extend(term['interesting_parents'])

            for term in go_annotations:
                if 'activity' in term['name']:
                    function = 'activity'
                elif 'regulator' in term['name']:
                    function = 'regulator'
                elif 'inhibitor' in term['name']:
                    function = 'inhibitor'
                elif 'binding' in term['name']:
                    function = 'binding'

        return function

    def is_buried(self):
        _log.debug("Checking if {} is buried".format(self.amino_acid.code))

        pao_feature = self.get_feature("PDB_ACCESS_CHAINONLY")

        if pao_feature:
            accessibility = pao_feature['score']

            if self.amino_acid.code in ['ALA', 'GLY']:
                return accessibility <= 4.5
            elif self.amino_acid.code in ['CYS', 'SER']:
                return accessibility <= 6.5
            elif self.amino_acid.code in ['PRO', 'VAL']:
                return accessibility <= 7.0
            elif self.amino_acid.code in ['THR']:
                return accessibility <= 7.5
            elif self.amino_acid.code in ['ASN', 'ASP']:
                return accessibility <= 8.0
            elif self.amino_acid.code in ['ILE', 'LEU', 'MET']:
                return accessibility <= 9.0
            elif self.amino_acid.code in ['HIS', 'LYS', 'ARG']:
                return accessibility <= 10.0
            elif self.amino_acid.code in ['GLN', 'GLU']:
                return accessibility <= 11.0
            elif self.amino_acid.code in ['TYR', 'PHE']:
                return accessibility <= 12.0
            elif self.amino_acid.code in ['TRP']:
                return accessibility <= 15.0
            else:
                assert False
        else:
            # Retrieve the accessibility data
            sa_feature = self.get_features('SOLVENT_ACCESS')[0]
            if sa_feature is None:
                return None

            if sa_feature['source'] == 'whatif':
                # If the accessibility is less then 25 square Angstrom (WhatIf
                # scale) the residue is buried
                return sa_feature['score'] <= 25.0
            elif sa_feature['source'] == 'reprof':
                # If the accessibility is less then 50 on the DAS scale the
                # residue is buried
                return sa_feature['score'] <= 50.0
            else:
                return None

    def get_touched_domains(self):
        touched_domains = []

        spatial_fts = self.get_features("SPATIAL")
        domain_fts = self.get_features("INTERPRO")
        for spatial_ft in spatial_fts:
            pos_to = spatial_ft['pos_to']
            touched_domains = [f for f in domain_fts
                               if pos_to >= f['beg'] and pos_to <= f['end']]

        _log.debug("Found {} unique contacted domains".format(
            len(touched_domains)))

        result = []
        for td in touched_domains:
            go_terms = td['go_terms']

            for gt in go_terms:
                if gt['interesting_parents']:
                    go_terms.extend(gt['interesting_parents'])

                category = 'unknown'
                if 'activity' in gt['name']:
                    category = 'activity'
                elif 'regulator' in gt['name']:
                    category = 'regulator'
                elif 'inhibitor' in gt['name']:
                    category = 'inhibitor'
                elif 'binding' in gt['name']:
                    category = 'binding'
                result.append(category)
        return list(set(result))

    def near_conserved_position(self, minimum_conservation):
        res_l_features = []
        if self._position > 1:
            res_l = self._sequence.get_residue(self._position - 1)
            res_l_features = res_l.get_features("PROFILE_HSSP")
            res_l_features = [f for f in res_l_features
                              if f['mutant'] == res_l.amino_acid.letter]

        res_r_features = []
        if self._position < len(self._sequence):
            res_r = self._sequence.get_residue(self._position + 1)
            res_r_features = res_r.get_features("PROFILE_HSSP")
            res_r_features = [f for f in res_r_features
                              if f['mutant'] == res_r.amino_acid.letter]

        features = itertools.chain(res_l_features, res_r_features)

        for feature in features:
            if feature['score'] >= minimum_conservation:
                return True
        return False

    def in_structural_element(self, name, pos_from, pos_to):
        features = self.get_features(name)
        for feature in features:
            d = feature['beg'] - 1
            dp = self._position - d
            if dp >= pos_from and dp <= pos_to:
                return True
        return False

    def has_modification(self):
        # Post-translational modifications are only valid on surface residues
        if self.is_buried():
            return False

        has_phos = self.has_feature("PHOSPHORYLATION")
        has_gly_site = self.has_feature("GLY_SITE")
        has_mod_res = self.has_feature("MOD_RES")

        return has_phos or has_gly_site or has_mod_res or \
            self.amino_acid.code == 'Pyl' or \
            self.amino_acid.code == 'Sec'

    def _load_features(self):
        # The mongo query doesn't need to adjust the position as the database
        # indexes are one-based.
        self._features = storage.find(
            'features',
            {
                'sequence_id': ObjectId(self._sequence.id),
                '$or': [
                    {'position': self._position},
                    {'beg': {'$lte': self._position},
                     'end': {'$gte': self._position}},
                    {'pos_from': self._position},
                    {'pos_to': self._position}
                ]
            }
        )
