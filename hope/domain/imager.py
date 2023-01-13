import logging
import os
import tempfile
from io import StringIO

from Bio.PDB.MMCIFParser import MMCIFParser
from Bio.PDB.PDBParser import PDBParser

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

    if 'SEQRES ' in pdb_content or "REMARK " in pdb_content or "COMPND " in pdb_content:
        structure = PDBParser().get_structure("struct", file=StringIO(pdb_content))

    elif "data_" in pdb_content:
        structure = MMCIFParser().get_structure("struct", filename=StringIO(pdb_content))
    else:
        raise ValueError("cannot determine the structure type, mmcif or pdb expected")

    rid = None
    chain_id = None
    for atom in structure.get_atoms():
        residue = atom.parent
        segid, resnum, inscode = residue.id
        residue_id = f"{resnum}{inscode}"

        chain = residue.parent

        if chain_id is None or chain.id != chain_id:
            i = 0
        chain_id = chain.id

        if rid is None or residue_id != rid:

            i += 1
            rid = residue_id

            if chain.id == pdb_chain and i == pdb_position:
                ch = chain.id
                rn = residue_id
                ic = ''

                if rn[-1].isalpha():
                    ic = rn[-1]
                    rn = rn[:-1]

                return (ch, int(rn), ic)

    raise RuntimeError("chain {} {}th residue not found in model/structure".format(pdb_chain, pdb_position))
