import re


def get_pdb_residue_start_position(pdb_content):
    # Find the first ATOM record and parse the position from it. If no ATOM
    # record is found, raise a ValueError.
    for line in pdb_content.split('\n'):
        if line[0:4] == 'ATOM':
            m = re.match('^ATOM\s+\w+\s+\w+\s+\w+\s+\w+\s+(\d+)', line)
            if not m:
                # If the regex didn't pass, let it continue in the hope that
                # other lines will pass.
                continue
            return int(m.group(1))
    raise ValueError("No ATOM records found in PDB file")
