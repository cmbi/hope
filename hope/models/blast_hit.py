import math
from enum import Enum


# TODO: Use properties (hit.type instead of hit.get_hit_type())


class BlastHit(object):

    class HitType(Enum):
        structure = 1
        template = 2

    def __init__(self, databank, accession_code):
        self._databank = databank
        self._accession_code = accession_code
        self._hit_type = None
        self._hsps = []

    def set_hit_type(self, hit_type):
        self._hit_type = hit_type

    def get_hit_type(self):
        return self._hit_type

    def get_accession_code(self):
        return self._accession_code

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
