from mongoengine import *

from hope.models.amino_acid import AminoAcid
from hope.models.sequence import Sequence


class Mutation(Document):
    position = IntField(required=True)
    mutant = EmbeddedReferenceField(AminoAcid, required=True)
    sequence = ReferenceField(Sequence, required=True)
