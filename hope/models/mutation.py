from mongoengine import *

from hope.models.amino_acid import AminoAcid


class Mutation(Document):
    position = IntField(required=True)
    mutant = EmbeddedDocumentField(AminoAcid, required=True)
    sequence = StringField(required=True)
