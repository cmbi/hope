from mongoengine import *

from hope.models.amino_acid import AminoAcid


class Mutation(Document):
    position = IntField(required=True)
    mutant = AminoAcidField(required=True)
