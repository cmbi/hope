import os
import logging

from hope.models.blast_hit import BlastHit
from hope.storage import storage
from hope.domain.models import get_aa_for_letter

from bson.objectid import ObjectId


_log = logging.getLogger(__name__)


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


class JobFactory(object):
    @staticmethod
    def make_job(report, method_data, sequence, position, mutant):
        # Create job
        job = Job(sequence, position, mutant)

        # Add features
        user_sequence = report.get_sequence('user')
        features = storage.find('features',
            {
                'sequence_id': ObjectId(user_sequence.id)
            }
        )
        features = map(FeatureFactory.make_feature, features)
        job.get_sequence('user').add_features(features)

        # Add PDB blast hit
        if method_data['best_blast_pdb']:
            bh = BlastHit('pdb', method_data['best_blast_pdb']['id'])
            if method_data['best_blast_pdb']['hit_type'] == 'TEMPLATE':
                ht = BlastHit.HitType.template
            else:
                ht = BlastHit.HitType.structure
            bh.set_hit_type(ht)
            job.set_blast_hit('pdb', bh)

        # Add SWU
        if method_data['best_blast_su']:
            bh = BlastHit('swissprot', method_data['best_blast_su']['id'])
            job.set_blast_hit('swissprot', bh)

        job.set_images(report.get_stills())
        job.set_movies(report.get_movies())

        return job


class Job(object):
    def __init__(self, sequence, position, mutant):
        if position < 1 or position > len(sequence) + 1:
            raise ValueError("Position {} outside sequence range 1-{}".format(
                position, len(sequence) + 1))

        self._sequences = {}
        self._sequences['user'] = Sequence(None, 'user', sequence)
        self._position = position
        self._mutant = get_aa_for_letter(mutant)
        self._wildtype = get_aa_for_letter(sequence[position - 1])
        self._blast_hits = {'pdb': None, 'swissprot': None}
        self._stills = []
        self._movies = []

    @property
    def wildtype(self):
        return self._wildtype

    @property
    def mutant(self):
        return self._mutant

    @property
    def position(self):
        return self._position

    def get_residue(self, position):
        sequence = self._sequences['user'].residues
        amino_acid = get_aa_for_letter(sequence[position - 1])
        return Residue(amino_acid, position)

    def find_features(self, position, feature_type):
        assert 'user' in self._sequences.keys()
        return self._sequences['user'].find_features(position, feature_type)

    def set_blast_hit(self, databank, blast_hit):
        if databank not in self._blast_hits.keys():
            raise ValueError("Unexpected BLAST databank '{}'".format(databank))
        self._blast_hits[databank] = blast_hit

    def get_blast_hit(self, databank):
        if databank not in self._blast_hits.keys():
            raise ValueError("Unexpected BLAST databank '{}'".format(databank))
        return self._blast_hits[databank]

    def add_sequence(self, sequence):
        source = sequence.get_source()
        if source in self._sequences.keys():
            raise ValueError("{} sequence already exists".format(source))
        self._sequences[source] = sequence
        return sequence

    def get_sequence(self, source):
        if source not in self._sequences.keys():
            raise ValueError("Unexpected source: '{}'".format(source))
        return self._sequences[source]

    def set_images(self, images):
        self._stills = images

    def set_movies(self, movies):
        self._movies = movies

    def get_images(self):
        return self._stills

    def get_movies(self):
        return self._movies

    def is_residue_buried(self, pos):
        # TODO: Not sure if this is the best place. Better than duplicating
        # code in any case.

        # XXX: This funcion return None in some cases, which isn't very truthy.
        _log.debug("Checking if {} is buried".format(pos))

        amino_acid = self.get_residue(pos).amino_acid

        # XXX: Using first feature. See Issue #80
        paos = self.find_features(pos, 'PDB_ACCESS_CHAINONLY')
        pao_feature = paos[0] if paos else None

        if pao_feature:
            accessibility = pao_feature.metadata['score']

            if amino_acid.code in ['ALA', 'GLY']:
                return accessibility <= 4.5
            elif amino_acid.code in ['CYS', 'SER']:
                return accessibility <= 6.5
            elif amino_acid.code in ['PRO', 'VAL']:
                return accessibility <= 7.0
            elif amino_acid.code in ['THR']:
                return accessibility <= 7.5
            elif amino_acid.code in ['ASN', 'ASP']:
                return accessibility <= 8.0
            elif amino_acid.code in ['ILE', 'LEU', 'MET']:
                return accessibility <= 9.0
            elif amino_acid.code in ['HIS', 'LYS', 'ARG']:
                return accessibility <= 10.0
            elif amino_acid.code in ['GLN', 'GLU']:
                return accessibility <= 11.0
            elif amino_acid.code in ['TYR', 'PHE']:
                return accessibility <= 12.0
            elif amino_acid.code in ['TRP']:
                return accessibility <= 15.0
            else:
                assert False
        else:
            # Retrieve the accessibility data
            # XXX: Using first feature. See Issue #80
            solvents = self.find_features(pos, 'SOLVENT_ACCESS')
            sa_feature = solvents[0] if solvents else None
            if sa_feature is None:
                return None

            if sa_feature.source == 'whatif':
                # If the accessibility is less then 25 square Angstrom (WhatIf
                # scale) the residue is buried
                return sa_feature.metadata['score'] <= 25.0
            elif sa_feature.source == 'reprof':
                # If the accessibility is less then 50 on the DAS scale the
                # residue is buried
                return sa_feature.metadata['score'] <= 50.0
            else:
                return None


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


# Not Persisted
class Residue(object):
    def __init__(self, amino_acid, position):
        self._amino_acid = amino_acid
        self._position = position

    @property
    def amino_acid(self):
        return self._amino_acid

    @property
    def position(self):
        return self._position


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
