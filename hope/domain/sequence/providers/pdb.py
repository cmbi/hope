import logging

from hope.domain.pdb import parse_atom_records
from hope.models import AminoAcid
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


class PdbSequenceProvider(object):
    @staticmethod
    def get_sequence(pdb_data, chain=None):
        """
        Gets the sequence for the given pdb_id and chain, parsing it from the
        PDB file data.

        If chain is given, only the residues for that chain are returned,
        otherwise, all residues are returned.
        """
        _log.info("Getting sequence from PDB file")
        atom_records = parse_atom_records(pdb_data)
        if len(atom_records) <= 0:
            raise ValueError("no atom records found")

        sequence = ""
        res_num = None
        for atom_record in atom_records:
            if chain is not None and atom_record['chain'] != chain:
                continue

            if res_num is None or atom_record['res_num'] != res_num:
                if atom_record['res_name'] in ['DA', 'DC', 'DG', 'DT']:
                    sequence += atom_record['res_name'][1]
                elif atom_record['res_name'] == 'HOH':
                    sequence += 'O'
                else:
                    sequence += AminoAcid.make_from_code(atom_record['res_name']).letter
            res_num = atom_record['res_num']
        return sequence

    @staticmethod
    def get_sequences(pdb_data):
        """
        Gets the sequences for all chains in the given PDB file data. Returns as a dict.
        """

        _log.info("Getting sequences from PDB file")
        atom_records = parse_atom_records(pdb_data)
        if len(atom_records) <= 0:
            raise ValueError("no atom records found")

        sequences = {}
        res_num = None
        for atom_record in atom_records:
            if atom_record['chain'] not in sequences:
                sequences[atom_record['chain']] = ""

            if res_num is None or atom_record['res_num'] != res_num:
                if atom_record['res_name'] in ['DA', 'DC', 'DG', 'DT']:
                    sequences[atom_record['chain']] += atom_record['res_name'][1]
                elif atom_record['res_name'] == 'HOH':
                    sequences[atom_record['chain']] += 'O'
                else:
                    sequences[atom_record['chain']] += AminoAcid.make_from_code(atom_record['res_name']).letter
            res_num = atom_record['res_num']

        _log.debug("found sequences {}".format(sequences))
        return sequences
