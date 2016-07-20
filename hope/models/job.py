import os

from mongoengine import *

from hope.models.blast_hit import BlastHit
from hope.models.mutation import Mutation
from hope.models.sequence import Sequence
from hope.models.structure import Structure


class Job(Document):
    workflow_id = StringField(required=True)
    sequence = ReferenceField(Sequence, required=True)
    mutation = ReferenceField(Mutation, required=True)
    blast_hit_pdb = ReferenceField(BlastHit)
    blast_hit_swu = ReferenceField(BlastHit)
    structure = ReferenceField(Structure)
    features = ListField(ReferenceField(Feature)
    stills = ListField(StringField)
    movies = ListField(StringField)

    # TODO: This will be replaced with mongoengine funkiness.
    def find_features(self, position, feature_type):
        pass

    # TODO: Are the following needed?
    # def get_images(self):
        # stills = {
            # still.rsplit('_')[-1]: os.path.join(
                # os.path.basename(os.path.dirname(still)),
                # os.path.basename(still))
            # for still in self._stills}
        # return stills

    # def get_movies(self):
        # movies = {
            # movie.rsplit('_')[-1]: os.path.join(
                # os.path.basename(os.path.dirname(movie)),
                # os.path.basename(movie))
            # for movie in self._movies}
        # return movies
