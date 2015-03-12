import logging

from hope.domain.models import get_aa_letter_for_code
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


class WhatifSequenceProvider(object):
    @staticmethod
    def get_sequence(accession_code):
        sequence = whatif.call('PDB_sequence', accession_code)
        return ''.join([get_aa_letter_for_code(str(r['residue']['type']))
                        for r in sequence])
