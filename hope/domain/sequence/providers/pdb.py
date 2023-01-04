import logging
from io import StringIO

from Bio.PDB.MMCIFParser import MMCIFParser
from Bio.PDB.PDBParser import PDBParser

from hope.models import AminoAcid
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


class PdbSequenceProvider(object):

    @staticmethod
    def _get_residues(atoms):
        residues = {}

        for atom in atoms:
            residue = atom.parent
            segid, resnum, inscode = residue.id
            residue_id = f"{segid}{resnum}{inscode}"

            chain = residue.parent

            if chain.id not in residues:
                residues[chain.id] = []

            if len(residues[chain.id]) <= 0 or residue_id != residues[chain.id][-1]["res_id"]:
                residues[chain.id].append({'res_id': residue_id,
                                           'res_name': residue.resname,
                                           'atoms': []})

            residues[chain.id][-1]['atoms'].append(atom.name)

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

        if 'SEQRES ' in pdb_data or "REMARK " in pdb_data or "COMPND " in pdb_data:
            structure = PDBParser().get_structure("struct", file=StringIO(pdb_data))

        elif "data_" in pdb_data:
            structure = MMCIFParser().get_structure("struct", filename=StringIO(pdb_data))
        else:
            raise ValueError("cannot determine the structure type, mmcif or pdb expected")

        atoms = list(structure.get_atoms())

        if len(atoms) <= 0:
            raise ValueError("no atom records found")

        sequence = ""

        residues = PdbSequenceProvider._get_residues(atoms)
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
            structure = PDBParser().get_structure("struct", file=StringIO(pdb_data))

        elif "data_" in pdb_data:
            structure = MMCIFParser().get_structure("struct", filename=StringIO(pdb_data))
        else:
            raise ValueError("cannot determine the structure type, mmcif or pdb expected")

        atoms = list(structure.get_atoms())

        if len(atoms) <= 0:
            raise ValueError("no atom records found")

        sequences = {}

        residues = PdbSequenceProvider._get_residues(atoms)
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
