import re
import logging


_log = logging.getLogger(__name__)


def get_pdb_residue_start_position(pdb_content):
    # Find the first ATOM record and parse the position from it. If no ATOM
    # record is found, raise a ValueError.
    for line in pdb_content.split('\n'):
        if line[0:4] == 'ATOM':
            m = re.match('^ATOM\\s+\\w+\\s+\\w+\\s+\\w+\\s+\\w+\\s+(\\d+)', line)
            if not m:
                # If the regex didn't pass, let it continue in the hope that
                # other lines will pass.
                continue
            return int(m.group(1))
    raise ValueError("No ATOM records found in PDB file")


"""
def get_pdb_residue_start_position(pdb_content):
    # Find the first ATOM record and parse the position from it. If no ATOM
    # record is found, raise a ValueError.
    for line in pdb_content.split('\n'):
        if line.startswith('ATOM'):
            m = line[23:26]
            if not m:
                # If the regex didn't pass, let it continue in the hope that
                # other lines will pass.
                continue
            return int(m)
    raise ValueError("No ATOM records found in PDB file")
"""


def parse_atom_records(pdb_data):
    atom_records = []
    model_num = None
    for line in pdb_data.split('\n'):
        if line.startswith('MODEL'):
            model_num = int(line[10:14])
        elif line.startswith('ENDMDL'):
            model_num = None

        if (line.startswith('ATOM') or line.startswith('HETATM')) and \
                (model_num is None or model_num == 1):
            res_name = line[17:20].strip()
            chain = line[21].strip()
            res_id = line[22:27].strip()
            atom_name = line[12:16].strip()

            atom_records.append({
                'atom_name': atom_name,
                'chain': chain,
                'res_id': res_id,
                'res_name': res_name,
                })

    return atom_records
