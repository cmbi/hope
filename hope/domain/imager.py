import logging
import os
import tempfile

from hope.domain import pdb, mmcif
from hope.services.yasara import yasara_script
from hope.services.types import ServiceError


_log = logging.getLogger(__name__)


def create_stills(pdb_content, pdb_chain, pdb_position, mutant_code):
    _log.info("Creating stills")

    assert len(mutant_code) == 3

    chain, res_num, insertion_code = _get_yasara_pos(pdb_content, pdb_chain, pdb_position)

    _log.info("Pos {} is yasara pos {}".format(pdb_position, res_num))

    script_filename = os.path.join(os.path.dirname(__file__), 'rt_stills.mcr')
    files = _create(script_filename, pdb_content, res_num, mutant_code, chain,
                    insertion_code)
    image_files = [f for f in files if os.path.splitext(f)[1] == '.png']
    return image_files


def create_movies(pdb_content, pdb_chain, pdb_position, mutant_code):
    _log.info("Creating movies")

    assert len(mutant_code) == 3

    chain, res_num, insertion_code = _get_yasara_pos(pdb_content, pdb_chain, pdb_position)

    script_filename = os.path.join(os.path.dirname(__file__), 'rt_movies.mcr')
    files = _create(script_filename, pdb_content, res_num, mutant_code, chain,
                    insertion_code)
    image_files = [f for f in files if os.path.splitext(f)[1] == '.gif']
    return image_files


def _create(script_filename, pdb_content, res_num, mutant, chain, ins_code):
    # Write the pdb content to a temporary file
    tmp_file = tempfile.NamedTemporaryFile(mode='w', prefix='tmp_pdb_',
                                           suffix='.pdb', delete=False)
    try:
        tmp_file.write(pdb_content)
        tmp_file.close()

        s = 'fig=\'{0}{1}_\' '
        s += 'resnum=\'{0}\' '
        s += 'target=\'{1}\' '
        s += 'chain=\'{2}\' '
        s += 'inscode=\'{3}\''
        args = s.format(res_num, mutant, chain, ins_code)
        files = yasara_script.run(script_filename, tmp_file.name, args)
        return files
    except ServiceError as e:
        raise ServiceError("Error while generating images {},".format(str(e)) +
                           "res_id={}{}, mutant={}, chain={},"
                           .format(res_num, ins_code, mutant, chain) +
                           "pdb_content={}".format(pdb_content))
    finally:
        os.remove(tmp_file.name)

def _get_yasara_pos(pdb_content, pdb_chain, pdb_position):
    if 'SEQRES ' in pdb_content:
        atom_records = pdb.parse_atom_records(pdb_content)
    else:
        atom_records = mmcif.parse_atom_records(pdb_content)

    rid = None
    chain_id = None
    for atom_record in atom_records:
        if chain_id is None or atom_record['chain'] != chain_id:
            i = 0
        chain_id = atom_record['chain']

        if rid is None or atom_record['res_id'] != rid:

            i += 1
            rid = atom_record['res_id']

            if atom_record['chain'] == pdb_chain and i == pdb_position:
                ch = atom_record['chain']
                rn = atom_record['res_id']
                ic = ''

                if rn[-1].isalpha():
                    ic = rn[-1]
                    rn = rn[:-1]

                return (ch, int(rn), ic)

    raise RuntimeError("chain {} {}th residue not found in model/structure".format(pdb_chain, pdb_position))
