import logging

from hope.models.amino_acid import AminoAcid
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


class WhatifSequenceProvider(object):
    @staticmethod
    def get_sequence(accession_code, chain=None):
        """
        Gets the sequence for the given accession code.

        If the chain is given, only the sequence for the given chain is
        returned; otherwise, the sequence for all chains is returned.

        whatif parses the sequence from the ATOM records in the PDB. This can
        result in a different sequence to that in the SEQRES records in the same
        PDB file.
        """
        seq = whatif.call('get_pdb_sequence', accession_code)['residues']

        if chain is not None:
            seq = [r for r in seq if r['chain'] == chain]

        aas = [AminoAcid.make_from_code(str(r['type'])).letter for r in seq]
        return ''.join(aas)
