import logging
from itertools import groupby

from hope.domain.factory import (make_point_feature, make_range_feature,
                                 make_contact_feature)
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)


class WhatifFeatureProvider(object):
    @staticmethod
    def get_features(ac_code):
        _log.info("Getting features for '{}' from whatif".format(ac_code))
        assert ac_code is not None

        ac_code = ac_code.lower()

        features = []
        features.extend(WhatifFeatureProvider._get_cysteine_bridges(ac_code))
        features.extend(WhatifFeatureProvider._get_cysteine_metal(ac_code))
        features.extend(WhatifFeatureProvider._get_hydrogen_bonds(ac_code))
        features.extend(WhatifFeatureProvider._get_ligand_contacts(ac_code))
        features.extend(WhatifFeatureProvider._get_spatial_contacts(ac_code))
        features.extend(WhatifFeatureProvider._get_metal_contacts_plus(ac_code))
        features.extend(WhatifFeatureProvider._get_multimer_contacts(ac_code))
        features.extend(WhatifFeatureProvider._get_nucleic_contacts(ac_code))
        features.extend(WhatifFeatureProvider._get_residue_dssp(ac_code))
        features.extend(WhatifFeatureProvider._get_salt_bridge(ac_code))
        features.extend(WhatifFeatureProvider._get_solvent_accessibility(
            ac_code))
        features.extend(WhatifFeatureProvider._get_torsion_angles(ac_code))

        # make_*_feature can return None for ignored features. Ensure it wasn't
        # added to the list.
        assert None not in features

        _log.info("Got {} features from whatif".format(len(features)))
        return features

    @staticmethod
    def _get_cysteine_bridges(ac_code):
        _log.info("Getting cysteine bridges")

        cysteine_bridges = whatif.call('ShowCysteineBridge', ac_code)

        features = []
        for cysteine_bridge in cysteine_bridges:
            residue1 = cysteine_bridge['cysteine'][0]
            residue2 = cysteine_bridge['cysteine'][1]
            pos_from = residue1['number']
            pos_to = residue2['number']

            if pos_from == pos_to:
                _log.warn("Cysteine bridge uses only one amino acid")

            if WhatifFeatureProvider._include_residue(residue1):
                if WhatifFeatureProvider._include_residue(residue2):
                    feature = make_contact_feature('DISULFID', 'whatif',
                                                   pos_from, pos_to)
                    features.append(feature)
                else:
                    feature = make_contact_feature('DISULFID', 'whatif',
                                                   pos_from, pos_from)
                    features.append(feature)
            else:
                if WhatifFeatureProvider._include_residue(residue2):
                    feature = make_contact_feature('DISULFID', 'whatif',
                                                   pos_to, pos_to)
                    features.append(feature)

        features = filter(lambda f: f is not None, features)

        _log.info("Got {} cysteine bridge features".format(len(features)))
        return features

    @staticmethod
    def _get_cysteine_metal(ac_code):
        _log.info("Getting cysteine metal")

        cysteine_metals = whatif.call('ShowCysteineMetal', ac_code)

        print cysteine_metals

        features = []
        for cysteine_metal in cysteine_metals:
            residue = cysteine_metal['cysteine'][0]
            if WhatifFeatureProvider._include_residue(residue):
                metal = cysteine_metal['cysteine'][1]
                position = residue['number']
                feature = make_point_feature('CYSTEINE_METAL_CONTACT',
                                             'whatif', position)
                feature['note'] = metal['type']
                features.append(feature)

        features = filter(lambda f: f is not None, features)

        _log.info("Got {} cysteine metal features".format(len(features)))
        return features

    @staticmethod
    def _get_hydrogen_bonds(ac_code):
        _log.info("Getting hydrogen bonds")

        backbone_atoms = ['N', 'O']
        hydrogen_bonds = whatif.call('ShowHydrogenBondsM', ac_code)

        features = []

        # Loop through the hydrogen bonds
        for hydrogen_bond in hydrogen_bonds:
            if len(hydrogen_bond['atom']) != 2:
                _log.warn("Hydrogen bond doesn't contain two atoms")
                continue

            # Fetch a list of atoms
            atoms = hydrogen_bond['atom']

            # Fetch the residues
            donor = atoms[0]['residue']
            acceptor = atoms[1]['residue']

            # skip hydrogen-bonds to/from residues we don't want
            if not WhatifFeatureProvider._include_residue(donor) or \
               not WhatifFeatureProvider._include_residue(acceptor):
                continue

            # Fetch the bond parameters
            params = hydrogen_bond['hydrogenbond_parameter']

            donor_atom_type = atoms[0]['atom_type'].strip()
            acceptor_atom_type = atoms[1]['atom_type'].strip()

            #  Check if the donor atom is part of the backbone
            if donor_atom_type in backbone_atoms:
                feature = make_contact_feature('BACKBONE_HYDROGEN_BOND',
                                               'whatif', donor['number'],
                                               acceptor['number'])
                feature['note'] = donor_atom_type
                feature['score'] = params[1]
                features.append(feature)
            else:
                feature = make_contact_feature('HYDROGEN_BOND', 'whatif',
                                               donor['number'],
                                               acceptor['number'])
                feature['note'] = donor_atom_type
                feature['score'] = params[1]
                features.append(feature)

            #  Check if the acceptor atom is part of the backbone
            if acceptor_atom_type in backbone_atoms:
                feature = make_contact_feature('BACKBONE_HYDROGEN_BOND',
                                               'whatif', acceptor['number'],
                                               donor['number'])
                feature['note'] = acceptor_atom_type
                feature['score'] = params[1]
                features.append(feature)
            else:
                feature = make_contact_feature('HYDROGEN_BOND', 'whatif',
                                               acceptor['number'],
                                               donor['number'])
                feature['note'] = acceptor_atom_type
                feature['score'] = params[1]
                features.append(feature)

        features = filter(lambda f: f is not None, features)
        _log.info("Got {} hydrogen bond features".format(len(features)))
        return features

    @staticmethod
    def _get_ligand_contacts(ac_code):
        _log.info("Getting ligand contacs")

        residue_vals = whatif.call('ShowDrugContactsShort', ac_code)
        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            value = residue_val['value']
            if WhatifFeatureProvider._include_residue(residue) and value > 0:
                types = ' ; '.join({r['type'] for r in residue_val['residues']})
                feature = make_point_feature('LIGAND', 'whatif',
                                             residue['number'])
                feature['note'] = types
                feature['score'] = value
                features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} ligand contact features".format(len(features)))
        return features

    @staticmethod
    def _get_metal_contacts_plus(ac_code):
        _log.info("Getting metal contacts (plus)")

        features = []
        residue_vals = whatif.call('HasMetalContactsPlus', ac_code)
        for residue_val in residue_vals:
            residue = residue_val['residue']
            value = residue_val['value']
            if WhatifFeatureProvider._include_residue(residue) and value > 0:
                types = ' ; '.join({a['atom_type']
                                    for a in residue_val['atom']})
                feature = make_point_feature('METAL', 'whatif',
                                             residue['number'])
                feature['note'] = types
                feature['score'] = value
                features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} metal contact features".format(len(features)))
        return features

    @staticmethod
    def _get_multimer_contacts(ac_code):
        _log.info("Getting multimer contacts")

        residue_values = whatif.call('HasMultimerContacts', ac_code)
        features = WhatifFeatureProvider._parse_residue_plus_values(
            "MULTIMER", residue_values)

        features = filter(lambda f: f is not None, features)
        _log.info("Got {} multimer contact features".format(len(features)))
        return features

    @staticmethod
    def _get_nucleic_contacts(ac_code):
        _log.info("Getting nucleic contacts")

        residue_vals = whatif.call('HasNucleicContacts', ac_code)
        features = WhatifFeatureProvider._parse_residue_plus_values(
            "PROTEIN_NUCLEIC", residue_vals)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} nucleic contact features".format(len(features)))
        return features

    @staticmethod
    def _get_residue_dssp(ac_code):
        _log.info("Getting residue dssp")

        features = []
        residue_vals = whatif.call('ResidueDSSP', ac_code)

        # Filter the residues to remove those that we cannot make features from
        filtered_rvs = [rv for rv in residue_vals
                        if WhatifFeatureProvider._include_residue(
                            rv['residue'])]

        # Group the residues by secondary structure type. The residues must not
        # be sorted first.
        grouped_rvs = groupby(filtered_rvs, lambda rv: rv['value'][0])

        # Create a feature for each group
        for group_rv in grouped_rvs:
            group = list(group_rv[1])
            beg_res = min(group, key=lambda g: g['residue']['number'])
            end_res = max(group, key=lambda g: g['residue']['number'])
            beg = beg_res['residue']['number']
            end = end_res['residue']['number']

            if group_rv[0] == 'H':
                feature = make_range_feature('HELIX', 'whatif', beg, end)
            elif group_rv[0] == 'S':
                feature = make_range_feature('STRAND', 'whatif', beg, end)
            elif group_rv[0] == 'C':
                feature = make_range_feature('COIL', 'whatif', beg, end)
            elif group_rv[0] == '?':
                # Whatif sometimes returns '?'. This is not exceptional
                # enough to be logged, but can be ignored.
                continue
            else:
                _log.warn("Unrecognised secondary structure type '{}'".format(
                    group_rv[0]))
                continue
            features.append(feature)

        features = filter(lambda f: f is not None, features)
        _log.info("Got {} residue dssp features".format(len(features)))
        return features

    @staticmethod
    def _get_salt_bridge(ac_code):
        _log.info("Getting salt bridge")

        residue_vals = whatif.call('HasSaltBridgePlus', ac_code)

        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            if 'residues' in residue:
                contact_residues = residue_val['residues']
                if len(contact_residues) == 0:
                    continue

                for contact_residue in contact_residues:
                    feature = make_contact_feature('SALT_BRIDGE', 'whatif',
                                                   residue['number'],
                                                   contact_residue['number'])
                    feature['score'] = residue_val['value']
                    features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} salt bridge features".format(len(features)))
        return features

    @staticmethod
    def _get_spatial_contacts(ac_code):
        _log.info("Getting spatial contacts")

        residue_vals = whatif.call('ListContactsNormal', ac_code)
        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            value = residue_val['value']
            if WhatifFeatureProvider._include_residue(residue) and value > 0:
                for other_residue in residue_val['residues']:
                    if WhatifFeatureProvider._include_residue(other_residue):
                        feature = make_contact_feature('SPATIAL', 'whatif',
                                                       residue['number'],
                                                       other_residue['number'])
                        feature['score'] = value
                        features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} spatial contact features".format(len(features)))
        return features

    @staticmethod
    def _get_solvent_accessibility(ac_code):
        _log.info("Getting solvent accessibility")

        residue_vals = whatif.call('ResidueAccessibilitySolvent', ac_code)
        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            position = residue['number']
            if WhatifFeatureProvider._include_residue(residue) and \
               residue_val['status'] is True:
                # T when all atoms in this residue are OK, F when one or more
                # are not OK - GV.
                feature = make_point_feature('SOLVENT_ACCESS', 'whatif',
                                             position)
                feature['score'] = residue_val['access_tot']
                features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} solvent accessibility features".format(
            len(features)))
        return features

    @staticmethod
    def _get_torsion_angles(ac_code):
        _log.info("Getting torsion angles")

        residue_vals = whatif.call('ResidueTorsionsBB', ac_code)
        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            if WhatifFeatureProvider._include_residue(residue):
                position = residue['number']

                feature = make_point_feature('PHI', 'whatif', position)
                if feature is not None:
                    feature['score'] = residue_val['angles']['phi']
                    features.append(feature)

                feature = make_point_feature('PSI', 'whatif', position)
                if feature is not None:
                    feature['score'] = residue_val['angles']['psi']
                    features.append(feature)

                feature = make_point_feature('OMEGA', 'whatif', position)
                if feature is not None:
                    feature['score'] = residue_val['angles']['omega']
                    features.append(feature)
        _log.info("Got {} torsion angle features".format(len(features)))
        return features

    @staticmethod
    def _include_residue(residue):
        if residue['chain'] == '-':
            return False

        # Some functions return values for DNA / RNA / mRNA, with type.length
        # greater than three.
        if len(residue['type'].strip()) > 3:
            return False

        # Some NMR files contain multiple models starting from 1: we only want 1
        return residue['model_number'] == 0 or residue['model_number'] == 1

    @staticmethod
    def _parse_residue_plus_values(feature_type, residue_values):
        features = []
        for residue_val in residue_values:
            residue = residue_val['residue']
            value = residue_val['value']
            if WhatifFeatureProvider._include_residue(residue) and value > 0:
                feature = make_point_feature(feature_type, 'whatif',
                                             residue['number'])
                feature['score'] = value
                features.append(feature)
        return features
