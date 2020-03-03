import logging
import re
import xml.etree.ElementTree as ET

from hope.services.mrs import mrs_search
from hope.services.types import ServiceError


_log = logging.getLogger(__name__)


class UniprotSequenceProvider(object):
    @staticmethod
    def get_sequence(uniprot_id):
        """
        Gets the sequence from uniprot for the given :param:`uniprot_id`.

        A uniprot id can be either the entry name (e.g. CBL_HUMAN) or the
        accession code (e.g. P22681).
        """
        text = mrs_search.call('GetEntry', 'uniprot', uniprot_id)
        lines = text.split('\n')

        i = 0
        while not lines[i].startswith('SQ '):
            if i >= len(lines):
                raise ServiceError("No 'SQ' found in entry {}".format(uniprot_id))
            i += 1

        f = i + 1
        while not lines[f].startswith('//'):
            if f >= len(lines):
                raise ServiceError("No '//' found in sequence of entry {}".format(uniprot_id))
            f += 1

        sequence = re.sub(r'\s+', '', ''.join(lines[i + 1: f]))

        return sequence
