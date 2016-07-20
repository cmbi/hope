import math
from enum import Enum

from mongoengine import *


class HitType(Enum):
    structure = 1
    template = 2


class BlastHit(Document):
    databank = StringField(required=True)
    ac_code = StringField(required=True)
    hit_type = HitTypeField(required=True) # TODO: or EnumField? oooh!
    hsps = ListField(DictField)

    # TODO: This becomes a customfield?

    # TODO: Is the output a percentage?
    def get_identity(self):
        """
        Returns identity * 100 / query length
        """
        if len(self._hsps) == 0:
            return 0

        identity = self._hsps[0]['identity']
        qlength = len(self._hsps[0]['queryAlignment']) - 1
        return identity * 100 / qlength

    def get_required_identity(self):
        """
        @see Twilight zone of protein sequence alignments, Burkhard Rost
        @see http:# dx.doi.org/10.1093/protein/12.2.85
        @return percentage required for modeling
        """
        if len(self._hsps) == 0:
            return 0

        aligned = len(self._hsps[0]['midline'])
        if aligned <= 11:
            return 100.0
        elif aligned > 11 and aligned <= 450:
            return 480 * pow(aligned, -0.32 * (1 + pow(math.e, -aligned / 1000)))
        else:
            return 19.5
