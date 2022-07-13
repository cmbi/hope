import math
from enum import Enum


class BlastHit(object):
    Type = Enum('Type', 'STRUCTURE TEMPLATE')

    def __init__(self, databank, ac_code):
        self._databank = databank
        self._ac_code = ac_code
        self._hit_type = None
        self._hsps = []

    @property
    def hit_type(self):
        return self._hit_type

    @hit_type.setter
    def hit_type(self, hit_type):
        self._hit_type = hit_type

    @property
    def ac_code(self):
        return self._ac_code

    def get_identity(self):
        """
        Return the hit identity as a percentage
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
        # elif aligned > 11 and aligned <= 450:
        elif 11 < aligned <= 450:
            return 480 * pow(aligned, -0.32 * (1 + pow(math.e, -aligned / 1000)))
        else:
            return 19.5
