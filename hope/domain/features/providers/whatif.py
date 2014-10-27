import logging

from hope.domain.features.factory import make_feature
from hope.services.whatif import whatif


_log = logging.getLogger(__name__)

# TODO: COPIED FROM JAVA: Use PDB_REDO wherever possible, but probably server
#       side rather than uploading with unstable upload-ACs

# TODO: Where is WhatifService initialised? Same as cache, etc?

# TODO: Can this be just functions or classmethod functions?
# TODO: Go through all functions once ported to see if map/reduce/filter can
#       make it more awesome!
# TODO: Docstrings.
# TODO: r_val, residue_val, res_val -> be consistent


class WhatifFeatureProvider(object):
    def get_features(self, ac_code):
        _log.info("Getting features for '{}' from whatif".format(ac_code))
        assert ac_code is not None

        # TODO: Should this happen somewhere else?
        ac_code = ac_code.lower()

        # TODO: Consider running asynchronously
        # In the original java code these methods were called asynchronously. In
        # python 2.7 their is limited support for this. python 3.2 has the
        # concurrency module and 3.4 the asyncio module.
        #
        # For now call synchronously.
        features = []
        features.extend(self._get_cysteine_bridges(ac_code))
        features.extend(self._get_cysteine_metal(ac_code))
        features.extend(self._get_hydrogen_bonds(ac_code))
        features.extend(self._get_ligand_contacts(ac_code))
        features.extend(self._get_spatial_contacts(ac_code))
        features.extend(self._get_metal_contacts_plus(ac_code))
        features.extend(self._get_multimer_contacts(ac_code))
        features.extend(self._get_nucleic_contacts(ac_code))
        features.extend(self._get_residue_dssp(ac_code))
        features.extend(self._get_salt_bridge(ac_code))
        features.extend(self._get_solvent_accessibility(ac_code))
        features.extend(self._get_torsion_angles(ac_code))

        # make_feature can return None for ignored features. Ensure it wasn't
        # added to the list.
        assert None not in features

        _log.info("Got {} features from whatif".format(len(features)))
        return features

    def _get_cysteine_bridges(self, ac_code):
        _log.info("Getting cysteine bridges")

        cysteine_bridges = whatif.call('ShowCysteineBridge', ac_code)

        features = []
        for cysteine_bridge in cysteine_bridges:
            residue1 = cysteine_bridge['cysteine'][0]
            residue2 = cysteine_bridge['cysteine'][1]
            start = residue1['number']
            end = residue2['number']

            if self._include_residue(residue1):
                if self._include_residue(residue2):
                    feature = make_feature("DISULFID", start, end, 'whatif')
                    features.append(feature)
                else:
                    feature = make_feature("DISULFID", start, start, 'whatif')
                    features.append(feature)
            else:
                if self._include_residue(residue2):
                    feature = make_feature("DISULFID", end, end, 'whatif')
                    features.append(feature)

        features = filter(lambda f: f is not None, features)

        _log.info("Got {} cysteine bridge features".format(len(features)))
        return features

    def _get_cysteine_metal(self, ac_code):
        _log.info("Getting cysteine metal")

        cysteine_metals = whatif.call('ShowCysteineMetal', ac_code)

        features = []
        for cysteine_metal in cysteine_metals:
            residue = cysteine_metal['cysteine'][0]
            if self._include_residue(residue):
                metal = cysteine_metal['cysteine'][1]
                start = residue['number']
                end = residue['number']
                feature = make_feature("CYSTEINE_METAL_CONTACT", start,
                                       end, 'whatif', note=metal['type_'])
                features.append(feature)

        features = filter(lambda f: f is not None, features)

        _log.info("Got {} cysteine metal features".format(len(features)))
        return features

    def _get_hydrogen_bonds(self, ac_code):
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
            if not self._include_residue(donor) or \
               not self._include_residue(acceptor):
                continue

            # Fetch the bond parameters
            params = hydrogen_bond['hydrogenbond_parameter']

            # TODO: Copied from java: waters are also passed as residue number,
            #       which raises warnings in the entryfactory

            donor_atom_type = atoms[0]['atom_type'].strip()
            acceptor_atom_type = atoms[1]['atom_type'].strip()

            #  Check if the donor atom is part of the backbone
            if donor_atom_type in backbone_atoms:
                feature = make_feature("BACKBONE_HYDROGEN_BOND",
                                       donor['number'],
                                       acceptor['number'],
                                       'whatif',
                                       note=donor_atom_type,
                                       properties={'score': params[1]})
                features.append(feature)
            else:
                feature = make_feature("HYDROGEN_BOND",
                                       donor['number'],
                                       acceptor['number'],
                                       'whatif',
                                       note=donor_atom_type,
                                       properties={'score': params[1]})
                features.append(feature)

            #  Check if the acceptor atom is part of the backbone
            if acceptor_atom_type in backbone_atoms:
                feature = make_feature("BACKBONE_HYDROGEN_BOND",
                                       acceptor['number'],
                                       donor['number'],
                                       'whatif',
                                       note=acceptor_atom_type,
                                       properties={'score': params[1]})
                features.append(feature)
            else:
                feature = make_feature("HYDROGEN_BOND",
                                       acceptor['number'],
                                       donor['number'],
                                       'whatif',
                                       note=acceptor_atom_type,
                                       properties={'score': params[1]})
                features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} hydrogen bond features".format(len(features)))
        return features

    def _get_ligand_contacts(self, ac_code):
        _log.info("Getting ligand contacs")

        residue_vals = whatif.call('ShowDrugContactsShort', ac_code)
        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            value = residue_val['value']
            if self._include_residue(residue) and value > 0:
                types = ' ; '.join({r['type'] for r in residue_val['residues']})
                feature = make_feature("LIGAND",
                                       residue['number'],
                                       residue['number'],
                                       'whatif',
                                       properties={'score': value},
                                       note=types)
                features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} ligand contact features".format(len(features)))
        return features

    def _get_metal_contacts_plus(self, ac_code):
        _log.info("Getting metal contacts (plus)")

        features = []
        residue_vals = whatif.call('HasMetalContactsPlus', ac_code)
        for r_val in residue_vals:
            residue = r_val['residue']
            value = r_val['value']
            if self._include_residue(residue) and value > 0:
                types = ' ; '.join({a['atom_type'] for a in r_val['atom']})
                feature = make_feature("METAL",
                                       residue['number'],
                                       residue['number'],
                                       'whatif',
                                       properties={'score': value},
                                       note=types)
                features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} metal contact features".format(len(features)))
        return features

    def _get_multimer_contacts(self, ac_code):
        _log.info("Getting multimer contacts")

        residue_values = whatif.call('HasMultimerContacts', ac_code)
        features = self._parse_residue_plus_values("MULTIMER", residue_values)

        features = filter(lambda f: f is not None, features)
        _log.info("Got {} multimer contact features".format(len(features)))
        return features

    def _get_nucleic_contacts(self, ac_code):
        _log.info("Getting nucleic contacts")

        residue_vals = whatif.call('HasNucleicContacts', ac_code)
        features = self._parse_residue_plus_values("PROTEIN_NUCLEIC",
                                                   residue_vals)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} nucleic contact features".format(len(features)))
        return features

    def _get_residue_dssp(self, ac_code):
        _log.info("Getting residue dssp")

        features = []
        residue_vals = whatif.call('ResidueDSSP', ac_code)
        for residue_val in residue_vals:
            residue = residue_val['residue']
            if self._include_residue(residue):
                start = residue['number']
                end = residue['number']

                # TODO: What is actually the value? Is is safe to take element
                #       0?
                # TODO: xssp-rest checks for more secondary structure types. Why
                #       doesn't hope?
                if residue_val['value'][0] == 'H':
                    feature = make_feature('HELIX', start, end, 'whatif')
                elif residue_val['value'][0] == 'S':
                    feature = make_feature('STRAND', start, end, 'whatif')
                elif residue_val['value'][0] == 'C':
                    feature = make_feature('COIL', start, end, 'whatif')
                elif residue_val['value'][0] == '?':
                    # Whatif sometimes returns '?'. This is not exceptional
                    # enough to be logged, but can be ignored.
                    continue
                else:
                    # TODO: Should this be fatal?
                    _log.warn("Unrecognised secondary structure " +
                              "type '{}'".format(residue_val['value'][0]))
                    continue
                features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} residue dssp features".format(len(features)))
        return features

    def _get_salt_bridge(self, ac_code):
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
                    feature = make_feature("SALT_BRIDGE",
                                           residue['number'],
                                           contact_residue['number'],
                                           'whatif',
                                           properties={
                                               'score': residue_val['value']})
                    features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} salt bridge features".format(len(features)))
        return features

    def _get_spatial_contacts(self, ac_code):
        _log.info("Getting spatial contacts")

        residue_vals = whatif.call('ListContactsNormal', ac_code)
        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            value = residue_val['value']
            if self._include_residue(residue) and value > 0:
                for other_residue in residue_val['residues']:
                    if self._include_residue(other_residue):
                        feature = make_feature("SPATIAL",
                                               residue['number'],
                                               other_residue['number'],
                                               'whatif',
                                               properties={'score': value})
                        features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} spatial contact features".format(len(features)))
        return features

    def _get_solvent_accessibility(self, ac_code):
        _log.info("Getting solvent accessibility")

        residue_vals = whatif.call('ResidueAccessibilitySolvent', ac_code)
        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            start = residue['number']
            end = residue['number']
            if self._include_residue(residue) and residue_val['status'] == 'T':
                # T when all atoms in this residue are OK, F when one or more
                # are not OK - GV.
                feature = make_feature("SOLVENT_ACCESS", start, end, 'whatif',
                                       properties={
                                           'score': residue_val['access_tot']})
                features.append(feature)
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} solvent accessibility features".format(
            len(features)))
        return features

    def _get_torsion_angles(self, ac_code):
        _log.info("Getting torsion angles")

        residue_vals = whatif.call('ResidueTorsionsBB', ac_code)
        features = []
        for residue_val in residue_vals:
            residue = residue_val['residue']
            if self._include_residue(residue):
                start = residue['number']
                end = residue['number']
                angles = residue_val['angles']
                features.append(make_feature("PHI", start, end, 'whatif',
                                             properties={
                                                 'score': angles['phi']}))
                features.append(make_feature("PSI", start, end, 'whatif',
                                             properties={
                                                 'score': angles['psi']}))
                features.append(make_feature("OMEGA", start, end, 'whatif',
                                             properties={
                                                 'score': angles['omega']}))
        features = filter(lambda f: f is not None, features)
        _log.info("Got {} torsion angle features".format(len(features)))
        return features

    def _include_residue(self, residue):
        if residue['chain'] == '-':
            return False

        # Some functions return values for DNA / RNA / mRNA, with type.length
        # greater than three.
        if len(residue['type'].strip()) > 3:
            return False

        # Some NMR files contain multiple models starting from 1: we only want 1
        # TODO: Does the above comment mean 0 isn't wanted? If so, what's going
        #       on below?
        return residue['model_number'] == 0 or residue['model_number'] == 1

    # TODO: Is this function really needed? With map/reduce/filter I suspect
    #       not.
    def _parse_residue_plus_values(self, feature_type, residue_values):
        features = []
        for r_val in residue_values:
            residue = r_val['residue']
            value = r_val['value']
            if self._include_residue(residue) and value > 0:
                feature = make_feature(feature_type,
                                       residue['number'],
                                       residue['number'],
                                       'whatif',
                                       properties={'score': value})
                features.append(feature)
        return features
