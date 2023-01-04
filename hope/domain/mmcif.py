#!/usr/bin/python

import logging

_log = logging.getLogger(__name__)


def _get_cif_values(string):

    values = []

    s = string.strip()
    while len(s)>0:
        if s[0] =='\'' or s[0] =='\"':
            quote = s[0]

            while True:
                i = s.find(quote, 1)
                if i == -1:
                    raise SyntaxError('Closing %s expected in %s' % (quote, string))
                if (i + 1) >= len(s) or s[i + 1] in [' ', '\n']:
                    break

            values.append( s[1:i] )
            s = s[i + 1:].strip()
        else:
            v = s.split()[0]
            values.append(v)
            s = s[len(v):].strip()

    return values


def parse_mmcif(data):
    categories = {}

    cat_id = ''
    values = []
    header = []
    inloop = False

    line_index = 0
    lines = data.split('\n')

    while True:
        line = lines[line_index]
        line_index += 1
        if len(line) ==0:
            break
        line = line.strip()

        if line.startswith('data_') or line.startswith('#'):
            if len(values) > 0 and len(values) < len(header):
                raise ValueError("{}: {}: too few values in {}".format(cat_id, header, values))

            inloop = False
            header = []
            values = []

        elif line == 'loop_':
            inloop = True

        elif line.startswith('_'):  # Starts with a variable id

            id_ = line.split()[0]

            if not id_.startswith('%s.' % cat_id):
                header = []

            cat_id, var_id = id_.split('.')

            if cat_id not in categories:
                categories[cat_id] = []

            if inloop:
                header.append(var_id)
            else:
                v = line[len(id_):].strip()
                if len(v) == 0:  # Expect the value on the next line
                    line = lines[line_index]
                    line_index += 1

                    if line.startswith(';'): # multiline value
                        v = line[1:].strip()

                        while True:
                            line = lines[line_index]
                            line_index += 1

                            if line.startswith(';'):
                                break

                            v += line.strip()

                        values = [v]
                    else:
                        values = _get_cif_values(line.strip())
                else:
                    values = _get_cif_values(v)

                if len(values) > 1:
                    raise SyntaxError('only 1 value expected for {}.{}, got: {}'.format(cat_id, var_id, values))
                value = values[0]
                values = []

                if len(categories[cat_id]) != 1:
                    categories[cat_id] = [{}]

                categories[cat_id][0][var_id] = value

        elif inloop:  # No variable id expected on this line
            if line.startswith(';'):  # multiline value
                i = len(values)
                values.append(line[1:].strip())

                while True:
                    line = lines[line_index]
                    line_index += 1

                    if line.startswith(';'):
                        break
                    values[i] += line.strip()
            else:
                values.extend(_get_cif_values(line))

            if len(values) == len(header):
                row = {}
                for i in range(len(header)):
                    row[header[i]] = values[i]

                categories[cat_id].append(row)
                values = []

            elif len(values) > len(header):
                raise ValueError('{}: too many values in: {}, expecting: {}'.format(cat_id, values, header))

    return categories


def parse_atom_records(data):
    categories = parse_mmcif(data)

    atom_records = []
    for atom_row in categories['_atom_site']:
        model_num = atom_row['pdbx_PDB_model_num']
        entity_id = atom_row['label_entity_id']
        chain_id = atom_row['auth_asym_id']
        res_name = atom_row['auth_comp_id']

        if atom_row['pdbx_PDB_ins_code'] != '?':
            res_id = atom_row['auth_seq_id'] + atom_row['pdbx_PDB_ins_code']
        else:
            res_id = atom_row['auth_seq_id']

        atom_name = atom_row['auth_atom_id']

        atom_records.append({
            'entity_id': entity_id,
            'model_number': model_num,
            'atom_name': atom_name,
            'chain': chain_id,
            'res_id': res_id,
            'res_name': res_name,
        })

    return atom_records

