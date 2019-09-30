import os
import logging

from hope.models.amino_acid import AminoAcid
from hope.models.blast_hit import BlastHit
from hope.models.residue import Residue
from hope.models.sequence import Sequence
from hope.models.feature import FeatureFactory
from hope.storage import storage

from bson.objectid import ObjectId


_log = logging.getLogger(__name__)


class Job(object):
    def __init__(self, report_id, user_sequence, user_position, mutant):
        if user_position < 1 or user_position > len(user_sequence) + 1:
            raise ValueError("Position {} outside sequence range 1-{}".format(
                user_position, len(user_sequence) + 1))

        self._report_id = report_id
        self._sequences = {}
        self._sequences['user'] = Sequence(None, 'user', user_sequence)
        self._user_position = user_position
        self._mutant = AminoAcid.make_from_letter(mutant)
        self._wildtype = AminoAcid.make_from_letter(user_sequence[user_position - 1])
        self._blast_hits = {'swissprot': None}
        self._stills = []
        self._movies = []
        self._structure = None
        self._model = None

    @property
    def report_id(self):
        return self._report_id

    @property
    def wildtype(self):
        return self._wildtype

    @property
    def mutant(self):
        return self._mutant

    @property
    def user_position(self):
        return self._user_position

    def set_structure(self, structure):
        self._structure = structure

    def set_model(self, model):
        self._model = model

    def get_id(self):
        return self._report_id

    def get_structure(self):
        return self._structure

    def get_model(self):
        return self._model

    def get_residue(self, user_position):
        user_sequence = self._sequences['user'].residues

        if user_position < 1 or user_position > len(user_sequence):
            msg = "Position must be between 1 and {}; got {}"
            raise ValueError(msg.format(len(user_sequence), user_position))
        amino_acid = AminoAcid.make_from_letter(user_sequence[user_position - 1])
        return Residue(amino_acid, user_position)

    def find_features(self, user_position, feature_type):
        assert 'user' in list(self._sequences.keys())
        return self._sequences['user'].find_features(user_position, feature_type)

    def set_blast_hit(self, databank, blast_hit):
        if databank not in list(self._blast_hits.keys()):
            raise ValueError("Unexpected BLAST databank '{}'".format(databank))
        self._blast_hits[databank] = blast_hit

    def get_blast_hit(self, databank):
        if databank not in list(self._blast_hits.keys()):
            raise ValueError("Unexpected BLAST databank '{}'".format(databank))
        return self._blast_hits[databank]

    def add_sequence(self, sequence):
        source = sequence.get_source()
        if source in list(self._sequences.keys()):
            raise ValueError("{} sequence already exists".format(source))
        self._sequences[source] = sequence
        return sequence

    def get_sequence(self, source):
        if source not in list(self._sequences.keys()):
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


class JobFactory(object):
    @staticmethod
    def make_job(report, user_sequence, user_position, mutant, structure, model,
                 blast_su, statuses):

        if user_position < 1 or user_position > len(user_sequence):
            raise ValueError("Position {} out of sequence range 1-{}"
                             .format(user_position, len(user_sequence)))

        # Create job
        job = Job(report.get_id(), user_sequence, user_position, mutant)

        # Add features
        user_sequence = report.get_sequence('user')
        features = storage.find('features',
            { 'sequence_id': ObjectId(user_sequence.id) }
        )
        features = list(map(FeatureFactory.make_feature, features))
        job.get_sequence('user').add_features(features)

        # add structure and model
        job.set_structure(structure)
        job.set_model(model)

        # Add swissprot/uniprot blast hit
        if blast_su:
            bh = BlastHit('swissprot', blast_su['id'])
            job.set_blast_hit('swissprot', bh)

        failed_stills = False
        failed_movies = False
        for status in statuses:
            if status['name'].lower() == 'create_stills' and \
                    status['status'] in ['FAILURE', 'REVOKED']:
                failed_stills = True
            if status['name'].lower() == 'create_movies' and \
                    status['status'] in ['FAILURE', 'REVOKED']:
                failed_movies = True

        if not failed_stills:
            job.set_images(report.get_stills())

        if not failed_movies:
            job.set_movies(report.get_movies())

        return job
