from hope.models import AminoAcid, Charge
from hope.report.elements import *


class ContactsSectionFactory(object):
    _METALS_TRANSLATE = {
            'Zinc 3': "Zinc",
            'ZN': "Zinc"
    }

    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section('Contacts')
        section = self._process_metal_contacts(section)
        section = self._process_disulfide_bridges(section)
        section = self._process_ligand_contacts(section)
        section = self._process_dna_interactions(section)
        section = self._process_nucleotide_interactions(section)
        section = self._process_hydrogen_bonds(section)
        section = self._process_bindings_sites(section)
        section = self._process_cross_links(section)
        section = self._process_salt_bridges(section)
        section = self._process_lipid_contacts(section)
        section = self._process_multimer_contacts(section)
        return section

    def _translate_metal_names(self, id_):
        if id_ in ContactsSectionFactory._METALS_TRANSLATE:
            return ContactsSectionFactory._METALS_TRANSLATE[id_]

        return id_

    def _process_metal_contacts(self, section):
        pos = self._job.user_position

        metals = self._job.find_features(pos, 'METAL')
        metals.extend(self._job.find_features(pos, 'CA_BIND'))
        metals.extend(self._job.find_features(pos, 'CYSTEINE_METAL_CONTACT'))

        if not metals:
            if self._job.find_features(pos - 1, 'METAL') or \
               self._job.find_features(pos + 1, 'METAL') or \
               self._job.find_features(pos - 1, 'CA_BIND') or \
               self._job.find_features(pos + 1, 'CA_BIND') or \
               self._job.find_features(pos - 1, 'CYSTEINE_METAL_CONTACT') or \
               self._job.find_features(pos + 1, 'CYSTEINE_METAL_CONTACT'):
                p = Paragraph()
                p.add(Text('contacts', 'metal_neighbour'))
                section.add(p)
        else:
            metal_names_included = set([])
            for metal in metals:
                p = Paragraph()
                if metal.feature_type == 'CA_BIND':
                    note = 'Calcium'
                elif metal.feature_type == 'CYSTEINE_METAL_CONTACT':
                    note = self._translate_metal_names(metal.metadata['note'])
                    p.add(Text('contacts', 'cysteine_metal', note))
                elif metal.feature_type == 'METAL':
                    note = self._translate_metal_names(metal.metadata['note'])
                    if metal.source == 'whatif':
                        if metal.metadata['score'] > 0.24:
                            p.add(Text('contacts', 'metal_whatif'))
                    elif metal.source == 'uniprot':
                        p.add(Text('contacts', 'metal_uniprot'))
                else:
                    note = 'unspecified metal'

                if note not in metal_names_included:
                    metal_names_included.add(note)

                    wld = self._job.wildtype
                    mut = self._job.mutant

                    if wld.size != mut.size:
                        if mut.size < wld.size:
                            p.add(Text('amino_acid', 'smaller'))
                        elif mut.size > wld.size:
                            p.add(Text('amino_acid', 'bigger'))
                        p.add(Text('contacts', 'metal_size_differs', note))

                    if wld.charge != mut.charge:
                        p.add(Text('contacts', 'charges_differ', note))
                        p.add(Text('amino_acid', 'charge', wld.charge.name,
                                         mut.charge.name))
                        if wld.charge == Charge.NEGATIVE:
                            if mut.charge == Charge.NEUTRAL:
                                p.add(Text('contacts', 'lost_negative_charge',
                                                 note))
                            else:
                                p.add(Text('contacts', 'intro_positive_charge',
                                                 note))
                        elif wld.charge == Charge.NEUTRAL:
                            if mut.charge == Charge.NEGATIVE:
                                p.add(Text('contacts', 'disturb_interaction',
                                                 note))
                            else:
                                p.add(Text('contacts', 'intro_positive_charge',
                                                 note))
                        elif wld.charge == Charge.POSITIVE:
                            p.add(Text('contacts', 'disturb_interaction', note))

                    if wld == AminoAcid.CYSTEINE and 'iron' in note:
                        p.add(Text('contacts', 'fes_disturbed'))

                section.add(p)

        return section

    def _process_disulfide_bridges(self, section):
        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        disulfides = self._job.find_features(pos, 'DISULFID')

        if not disulfides:
            disulfides = self._job.find_features(pos - 1, 'DISULFID')
            disulfides.extend(self._job.find_features(pos + 1, 'DISULFID'))

            if disulfides:
                if wld.different_to(mut):
                    p = Paragraph()
                    p.add(Text('contacts', 'ss_bridge_neighbour'))
                    section.add(p)
        else:
            # There can only be one
            disulfide = disulfides[0]
            if disulfide.source == 'whatif':
                p = Paragraph()
                p.add(Text('contacts', 'ss_bridge_whatif'))
                section.add(p)
            elif disulfide.source == 'uniprot':
                p = Paragraph()
                p.add(Text('contacts', 'ss_bridge_uniprot'))
                section.add(p)
            else:
                assert False

            if wld.different_to(mut):
                p = Paragraph()
                p.add(Text('contacts', 'aa_prop_differ'))
                section.add(p)

        return section

    def _process_ligand_contacts(self, section):
        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        ligands = self._job.find_features(pos, 'LIGAND')

        if not ligands:
            ligands = self._job.find_features(pos - 1, 'LIGAND')
            ligands.extend(self._job.find_features(pos + 1, 'LIGAND'))
            if len(ligands) > 0:
                if wld.different_to(mut):
                    p = Paragraph()
                    p.add(Text('contacts', 'ligand_neighbour'))
                    section.add(p)
        else:
            for ligand in ligands:
                if ligand.source == 'whatif':
                    p = Paragraph()
                    p.add(Text('contacts', 'ligand_whatif'))
                    url = "http://ligand-expo.rcsb.org/pyapps/ldHandler.py?formid=cc-index-search&target={}&operation=ccid".format(ligand.metadata['note'])
                    p.add(Link(ligand.metadata['note'], url))
                    section.add(p)

            if wld.different_to(mut):
                p = Paragraph()
                p.add(Text('contacts', 'ligand_aa_prop_differ'))
                section.add(p)
        return section

    def _process_dna_interactions(self, section):
        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        p_nucleics = self._job.find_features(pos, 'PROTEIN_NUCLEIC')
        dna_binds = self._job.find_features(pos, 'DNA_BIND')

        if not p_nucleics and not dna_binds:
            p_nucleics = self._job.find_features(pos - 1, 'PROTEIN_NUCLEIC')
            p_nucleics.extend(self._job.find_features(pos + 1, 'PROTEIN_NUCLEIC'))
            dna_binds = self._job.find_features(pos - 1, 'DNA_BIND')
            dna_binds.extend(self._job.find_features(pos + 1, 'DNA_BIND'))

            if p_nucleics or dna_binds:
                if wld.different_to(mut):
                    p = Paragraph()
                    p.add(Text('contacts', 'dna_int_neighbour'))
                    section.add(p)
        elif p_nucleics:
            # XXX: The source of the feature matters. Due to issue #80 we may
            # not be selecting the most optimal.
            p_nucleic = p_nucleics[0]
            if p_nucleic.source != 'whatif' or \
               p_nucleic.metadata['score'] >= 0.25:
                if wld.different_to(mut):
                    p = Paragraph()
                    p.add(Text('contacts', 'dna_int_aa_prop_differ'))
                    if dna_binds:
                        dna_bind = dna_binds[0]
                        p.add(Text('contacts', 'dna_int_uniprot',
                                   dna_bind.metadata['note']))
                    elif p_nucleic:
                        p.add(Text('contacts', 'dna_int_whatif'))
                    section.add(p)
        return section

    def _process_nucleotide_interactions(self, section):
        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        np_binds = self._job.find_features(pos, 'NP_BIND')

        if not np_binds:
            np_binds = self._job.find_features(pos - 1, 'NP_BIND')
            np_binds.extend(self._job.find_features(pos + 1, 'NP_BIND'))
            if np_binds:
                p = Paragraph()
                p.add(Text('contacts', 'nuc_int_neighbour'))
                section.add(p)
        else:
            if wld.different_to(mut):
                np_bind = np_binds[0]
                p = Paragraph()
                p.add(Text('contacts', 'nuc_int_aa_prop_differ',
                           np_bind.metadata['note']))
                section.add(p)
        return section

    def _process_hydrogen_bonds(self, section):
        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        h_bonds = self._job.find_features(pos, 'HYDROGEN_BOND')
        h_bonds = [f for f in h_bonds
                   if f.metadata['score'] <= 3.5
                   and f.metadata['note'] not in ['O', 'N']
                   and f.pos_from == pos]

        if h_bonds:
            h_bonds_valid = [f for f in h_bonds if f.pos_to is not None]
            if h_bonds_valid:
                p1 = Paragraph()
                p1.add(Text('contacts', 'hbond'))
                l1 = List()
                for h_bond in h_bonds_valid:
                    residue = self._job.get_residue(h_bond.pos_to)
                    l1.add(Text('contacts', 'hbond_acceptor',
                                residue.amino_acid.name, h_bond.pos_to))
                p1.add(l1)
                section.add(p1)

            if wld.size != mut.size:
                p = Paragraph()
                p.add(Text('contacts', 'hbond_size_differs'))
                section.add(p)

            if wld.hydrophobicity != mut.hydrophobicity:
                p = Paragraph()
                p.add(Text('contacts', 'hbond_hydr_differs'))
                section.add(p)
        return section

    def _process_bindings_sites(self, section):
        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        bindings = self._job.find_features(pos, 'BINDING')
        sites = self._job.find_features(pos, 'SITES')

        if not bindings or not sites:
            bindings = self._job.find_features(pos - 1, 'BINDING')
            bindings.extend(self._job.find_features(pos + 1, 'BINDING'))
            sites = self._job.find_features(pos - 1, 'SITES')
            sites.extend(self._job.find_features(pos + 1, 'SITES'))
            if bindings or sites:
                if wld.different_to(mut):
                    p = Paragraph()
                    p.add(Text('contacts', 'bindingsite_neighbour'))
                    section.add(p)
        else:
            if wld.different_to(mut):
                p = Paragraph()
                p.add(Text('contacts', 'bindingsite_aa_prop_differ',
                           binding[0].metadata['note']))
                section.add(p)

        return section

    def _process_cross_links(self, section):
        pos = self._job.user_position

        crosslinks = self._job.find_features(pos, 'CROSSLINK')
        if crosslinks:
            section.add(Text('contacts', 'crosslink'))
        return section

    def _process_salt_bridges(self, section):
        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        salt_bridges = self._job.find_features(pos, 'SALT_BRIDGE')
        salt_bridges = [x for x in salt_bridges
                        if x.pos_from == pos and x.pos_to is not None]

        if salt_bridges:
            p = Paragraph()
            p.add(Text('contacts', 'salt_bridge'))
            section.add(p)


        if len(salt_bridges) > 0:
            p = Paragraph()
            l1 = List()
            for salt_bridge in salt_bridges:
                residue = self._job.get_residue(salt_bridge.pos_to)
                l1.add(Text('contacts', 'salt_bridge_contact',
                            residue.amino_acid.name,
                            salt_bridge.pos_to))
            p.add(l1)
            section.add(p)

        if salt_bridges and wld.charge != mut.charge:
            p = Paragraph()
            p.add(Text('contacts', 'salt_bridge_charge_differs'))
            section.add(p)

        return section

    def _process_lipid_contacts(self, section):
        pos = self._job.user_position

        # XXX: Using first feature. See Issue #80
        lipids = self._job.find_features(pos, 'LIPID')
        if lipids:
            section.add(Text('contacts', 'lipid', lipids[0].metadata['note']))
        return section

    def _process_multimer_contacts(self, section):
        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        multimers = self._job.find_features(pos, 'MULTIMER')
        access_assemblies = self._job.find_features(pos, 'PISA_ACCESS_ASSEMBLY')
        access_chains = self._job.find_features(pos, 'PDB_ACCESS_CHAINONLY')

        if multimers:
            if access_assemblies and access_chains:
                if access_assemblies[0].metadata['score'] < \
                   access_chains[0].metadata['score']:
                    section.add(Text('contacts', 'multimer_pdb_pisa'))
                else:
                    section.add(Text('contacts', 'multimer_pdb'))
            else:
                section.add(Text('contacts', 'multimer_pdb'))

            if wld.size != mut.size:
                if wld.size > mut.size:
                    section.add(Text('contacts', 'multimer_wt_bigger'))
                else:
                    section.add(Text('contacts', 'multimer_wt_smaller'))

            if wld.hydrophobicity != mut.hydrophobicity:
                if wld.hydrophobicity.value > mut.hydrophobicity.value:
                    section.add(Text('contacts', 'multimer_wt_hydrophobe'))
                else:
                    section.add(Text('contacts', 'multimer_mt_hydrophobe'))

            if wld.charge != mut.charge:
                salt_bridges = self._job.find_features(pos, 'SALT_BRIDGES')
                salt_bridges = [f for f in salt_bridges
                                if f.pos_from == pos
                                and f.pos_to
                                and f.metadata['score'] > 0.25]
                if salt_bridges:
                    if mut.charge == Charge.NEUTRAL:
                        section.add(Text('contacts', 'multimer_lost_salt_bridge'))
                    else:
                        section.add(Text('contacts', 'multimer_lost_salt_bridge_repulsion'))
        else:
            if access_assemblies and access_chains:
                if access_assemblies[0].metadata['score'] < \
                   access_assemblies[0].metadata['score']:
                    section.add(Text('contacts', 'multimer_pisa'))

                    if wld.size != mut.size:
                        if wld.size > mut.size:
                            section.add(Text('contacts', 'multimer_wt_bigger'))
                        else:
                            section.add(Text('contacts', 'multimer_wt_smaller'))

                    if wld.hydrophobicity != mut.hydrophobicity:
                        if wld.hydrophobicity.value > mut.hydrophobicity.value:
                            section.add(Text('contacts', 'multimer_wt_hydrophobe'))
                        else:
                            section.add(Text('contacts', 'multimer_mt_hydrophobe'))

                    if wld.charge != mut.charge:
                        salt_bridges = self._job.find_features(pos, 'SALT_BRIDGES')
                        salt_bridges = [f for f in salt_bridges
                                        if f.pos_from == pos
                                        and f.pos_to
                                        and f.metadata['score'] > 0.25]
                        if salt_bridges:
                            if mut.charge == Charge.NEUTRAL:
                                section.add(Text('contacts', 'multimer_lost_salt_bridge'))
                            else:
                                section.add(Text('contacts', 'multimer_lost_salt_bridge_repulsion'))
        return section
