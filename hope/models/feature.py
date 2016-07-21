from mongoengine import *


class Feature(Document):
    # TODO: source should be an enum
    # TODO: feature_type should be an enum

    feature_type = StringField(required=True)
    source = StringField(required=True)
    metadata = DictField()

    meta = {
        'abstract': True,
        'allow_inheritance': True
    }

    def is_at_position(self, position):
        raise NotImplemented

# TODO: validation

class PointFeature(Feature):
    position = IntField(required=True)

    def is_at_position(self, position):
        return self._position == position


class ContactFeature(Feature):
    pos_from = IntField(required=True)
    pos_to = IntField(required=True)

    def is_at_position(self, position):
        return self._pos_from == position or self._pos_to == position


class RangeFeature(Feature):
    pos_beg = IntField(required=True)
    pos_end = IntField(required=True)

    def is_at_position(self, position):
        return self._pos_beg <= position and position <= self._pos_end
