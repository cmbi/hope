import logging

from hope.domain.fasta import parse_sequence
from hope.services.mrs import mrs_search


_log = logging.getLogger(__name__)


class MrsSequenceProvider(object):
    @staticmethod
    def get_sequence(pdb_id):
        """
        Gets the sequence from mrs for the given :param:`pdb_id`.
        """
        result = mrs_search.call("GetEntry", "pdb", pdb_id, "fasta")
        return parse_sequence(result)
