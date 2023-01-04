import logging

from hope.domain import pdb, mmcif
from hope.models import AminoAcid
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


class PdbSequenceProvider(object):

    @staticmethod
    def _get_residues(atom_records):
        residues = {}

        for atom_record in atom_records:
            if atom_record['chain'] not in residues:
                residues[atom_record['chain']] = []

            if len(residues[atom_record['chain']]) <= 0 or atom_record['res_id'] != residues[atom_record['chain']][-1]['res_id']:
                residues[atom_record['chain']].append({'res_id': atom_record['res_id'],
                                                       'res_name': atom_record['res_name'],
                                                       'atoms': []})

            residues[atom_record['chain']][-1]['atoms'].append(atom_record['atom_name'])

        return residues

    @staticmethod
    def _is_nucleic_acid(residue):
        return residue['res_name'] in ['DA', 'DC', 'DG', 'DT', 'A', 'C', 'G', 'U']

    @staticmethod
    def _is_water(residue):
        return residue['res_name'] == 'HOH'

    @staticmethod
    def _has_backbone(residue):
        return 'CA' in residue['atoms'] and 'N' in residue['atoms'] and 'C' in residue['atoms'] and 'O' in residue['atoms']

    @staticmethod
    def get_sequence(pdb_data, chain=None):
        """
        Gets the sequence for the given pdb_id and chain, parsing it from the
        PDB file data.

        If chain is given, only the residues for that chain are returned,
        otherwise, all residues are returned.
        """

        if 'SEQRES ' in pdb_data:
            atom_records = pdb.parse_atom_records(pdb_data)
        else:
            atom_records = mmcif.parse_atom_records(pdb_data)

        if len(atom_records) <= 0:
            raise ValueError("no atom records found")

        sequence = ""

        residues = PdbSequenceProvider._get_residues(atom_records)
        for chain_id in residues:
            if chain is not None and chain_id != chain:
                continue

            for residue in residues[chain_id]:
                if PdbSequenceProvider._is_nucleic_acid(residue):
                    continue
                elif PdbSequenceProvider._is_water(residue):
                    continue
                elif PdbSequenceProvider._has_backbone(residue):  # amino acid assumed
                    sequence += AminoAcid.make_from_code(residue['res_name']).letter

        return sequence

    @staticmethod
    def get_sequences(pdb_data):
        """
        Gets the sequences for all chains in the given PDB file data. Returns as a dict.
        """

        if 'SEQRES ' in pdb_data or "REMARK " in pdb_data or "COMPND " in pdb_data:
            atom_records = pdb.parse_atom_records(pdb_data)

        elif "data_" in pdb_data:
            atom_records = mmcif.parse_atom_records(pdb_data)
        else:
            raise ValueError("cannot determine the structure type, mmcif or pdb expected")

        if len(atom_records) <= 0:
            raise ValueError("no atom records found")

        sequences = {}

        residues = PdbSequenceProvider._get_residues(atom_records)
        for chain in residues:
            sequences[chain] = ""

            for residue in residues[chain]:
                if PdbSequenceProvider._is_nucleic_acid(residue):
                    continue
                elif PdbSequenceProvider._is_water(residue):
                    continue
                elif PdbSequenceProvider._has_backbone(residue):  # amino acid assumed
                    sequences[chain] += AminoAcid.make_from_code(residue['res_name']).letter

        _log.debug("found sequences {}".format(sequences))
        return sequences
