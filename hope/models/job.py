import os

from mongoengine import *

from hope.models.blast_hit import BlastHit
from hope.models.feature import Feature
from hope.models.mutation import Mutation
from hope.models.structure import Structure


class Job(Document):
    workflow_id = StringField(required=True)
    mutation = ReferenceField(Mutation, required=True)
    created_on = DateTimeField()
    blast_hit_pdb = ReferenceField(BlastHit)
    blast_hit_swu = ReferenceField(BlastHit)
    structure = ReferenceField(Structure)
    features = ListField(ReferenceField(Feature))
    stills = ListField(StringField)
    movies = ListField(StringField)
    tasks = ListField(DictField(), default=[])
