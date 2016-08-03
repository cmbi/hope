from hope.report.elements import *
from hope.domain.models import aa_differ


class StructureSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Structure")

        section = self._process_active_site(section)
        section = self._process_transmembrane_domains(section)
        section = self._process_intramembrane_domains(section)
        section = self._process_domains(section)
        section = self._process_motifs(section)
        section = self._process_regions(section)
        section = self._process_zinc_fingers(section)
        section = self._process_signal_peptides(section)
        section = self._process_transit_peptides(section)
        section = self._process_repeats(section)
        section = self._process_topological_domains(section)
        section = self._process_proline_effect(section)
        section = self._process_glycine_effect(section)

        # only show the secondary structure report if structure doesn't provide
        # any information.
        # TODO: It would be nicer if the condition were something like:
        #       `if no_structure`.
        if len(section.elements) == 0:
            section = self._process_secondary_structure(section)
        return section

    def _process_active_site(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        active_sites = self._job.find_features(pos - 1, 'ACT_SITE')
        active_sites.extend(self._job.find_features(pos + 1, 'ACT_SITE'))
        if active_sites:
            if aa_differ(wld, mut):
                p = Paragraph()
                p.add(Text('structure', 'active_site'))
                section.add(p)
        return section

    def _process_transmembrane_domains(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        transmems = self._job.find_features(pos, 'TRANSMEM')
        if transmems:
            if transmems[0].source == 'uniprot':
                section.add(Text('structure', 'transmem_uniprot'))
            elif transmems[0].source == 'reprof':
                section.add(Text('structure', 'transmem_reprof'))

            # XXX: Explicitly checking for multiple. See Issue #80.
            if len(transmems) > 1:
                if wld.charge != mut.charge:
                    section.add(Text('amino_acid', 'charge', wld.charge.name,
                                     mut.charge.name))
                section.add(Text('structure', 'transmem_charge_differs'))

                if wld.size != mut.size:
                    # TODO: This is duplicated from amino_acid.
                    if mut.size < wld.size:
                        section.add(Text('amino_acid', 'smaller'))
                    elif mut.size > wld.size:
                        section.add(Text('amino_acid', 'bigger'))
                    section.add(Text('structure', 'transmem_size_differs'))

                if wld.hydrophobicity != mut.hydrophobicity:
                    # TODO: This is duplicated from amino_acid
                    if wld.letter != 'G' or mut.letter != 'G':
                        if wld.hydrophobicity.value > mut.hydrophobicity.value:
                            section.add(
                                Text('amino_acid', 'wld_more_hydrophobic'))
                        else:
                            section.add(
                                Text('amino_acid', 'mut_more_hydrophobic'))
                    section.add(Text('structure', 'transmem_hydr_differs'))
            else:
                # There is only one transmembrane domain
                if wld.size != mut.size:
                    # TODO: This is duplicated from amino_acid.
                    if mut.size < wld.size:
                        section.add(Text('amino_acid', 'smaller'))
                    elif mut.size > wld.size:
                        section.add(Text('amino_acid', 'bigger'))
                    section.add(Text('structure', 'transmem_size_differs_one_tmb'))

                if wld.hydrophobicity != mut.hydrophobicity:
                    # TODO: This is duplicated from amino_acid
                    if wld.letter != 'G' or mut.letter != 'G':
                        if wld.hydrophobicity.value > mut.hydrophobicity.value:
                            section.add(
                                Text('amino_acid', 'wld_more_hydrophobic'))
                        else:
                            section.add(
                                Text('amino_acid', 'mut_more_hydrophobic'))
                    section.add(Text('structure', 'transmem_hydr_differs_one_tmb'))
        return section

    def _process_intramembrane_domains(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        intramems = self._job.find_features(pos, 'INTRAMEM')

        if intramems:
            section.add(Text('structure', 'intramem'))

            if wld.hydrophobicity != mut.hydrophobicity:
                # TODO: What is special about these amino acids? What is it
                # really checking? Something to do with hydrophobicity. Can I
                # just check the attribute on the amino acid?
                if wld.letter in 'FCVIPWALM':
                    section.add(Text('structure', 'intramem_mut_hydrophobic'))
                elif wld.letter in 'RKDENQHYST':
                    section.add(Text('structure', 'intramem_mut_hydrophylic'))

            if wld.size != mut.size:
                if wld.size > mut.size:
                    section.add(Text('structure', 'intramem_mut_smaller'))
                else:
                    section.add(Text('structure', 'intramem_mut_bigger'))
        return section

    def _process_domains(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Explicitly uses all features, but doesn't check for duplicates.
        #      See Issue #80.
        domains = self._job.find_features(pos, 'DOMAIN')
        if domains and aa_differ(wld, mut):
            section.add(Text('structure', 'domain'))
            l = List()
            map(lambda d: l.add(String(d.metadata['note'])), domains)
            section.add(l)
            section.add(Text('structure', 'domain_props'))
        return section

    def _process_motifs(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        motifs = self._job.find_features(pos, 'MOTIF')
        if motifs and aa_differ(wld, mut):
            section.add(Text('structure', 'domain_motif',
                             motifs[0].metadata['note']))
        return section

    def _process_regions(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        regions = self._job.find_features(pos, 'REGION')
        if regions and aa_differ(wld, mut):
            section.add(Text('structure', 'domain_region',
                             regions[0].metadata['note']))
        return section

    def _process_zinc_fingers(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        fingers = self._job.find_features(pos, 'ZN_FING')
        if fingers and aa_differ(wld, mut):
            section.add(Text('structure', 'domain_finger'))
        return section

    def _process_signal_peptides(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        signals = self._job.find_features(pos, 'SIGNAL')
        if signals:
            section.add(Text('structure', 'signal_peptide'))
            if aa_differ(wld, mut):
                section.add(Text('structure', 'signal_peptide_aa_prop_differ'))
            else:
                section.add(Text('structure', 'signal_peptide_aa_prop_equal'))
        return section

    def _process_transit_peptides(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        tr_peptides = self._job.find_features(pos, 'TRANSIT_PEPTIDES')
        if tr_peptides:
            section.add(Text('structure', 'transit_peptide',
                             tr_peptides[0].source))
        return section

    def _process_repeats(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        repeats = self._job.find_features(pos, 'REPEAT')
        if repeats:
            if aa_differ(wld, mut):
                section.add(Text('structure', 'repeated', repeats[0].source))
        return section

    def _process_topological_domains(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature. See Issue #80
        top_domains = self._job.find_features(pos, 'TOPO_DOM')
        if top_domains:
            note = top_domains[0].metadata['note']
            if aa_differ(wld, mut) and \
               note not in ['Cytoplasmic', 'Extracellular']:
                section.add(Text('structure', 'repeated', note))
        return section

    def _process_proline_effect(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # TODO: Support clearer comparision e.g. mut != AminoAcid.Proline
        if mut.letter != 'P':
            if wld.letter == 'P':
                section.add(Text('structure', 'proline_wildtype'))
        else:
            # XXX: Using last feature. See Issue #80
            helices = self._job.find_features(pos, 'HELIX')
            if helices:
                if mut.letter == 'P':
                    # Is the current position one of the first three residues
                    # of a helix?
                    # TODO: Condition was residue.in_structural_element
                    h_pos = (pos - helices[-1]['beg']) + 1
                    if h_pos >= 1 and h_pos <= 3:
                        if helices[-1].source == 'whatif':
                            section.add(Text('structure', 'helix_whatif'))
                        elif helices[-1].source == 'uniprot':
                            section.add(Text('structure', 'helix_uniprot'))
                        elif helices[-1].source == 'reprof':
                            section.add(Text('structure', 'helix_reprof'))
                        section.add(Image('images/proline_in_helix.jpg'))
                        section.add(Text('structure', 'helix_proline_mut'))
                    else:
                        proline_mutations = self._job.find_features(
                                pos, 'PROLINE_MUTATION')
                        if proline_mutations:
                            if proline_mutations[0]['value'] > 0.5:
                                section.add(Text('structure',
                                                 'helix_proline_stabelise'))
                else:
                    # Mutated into another residue other than a proline
                    # TODO: More descriptive condition: what is it checking?
                    if wld.letter in 'AMELK' and mut.letter not in 'AMELK':
                        if helices[-1].source == 'whatif':
                            section.add(Text('structure', 'helix_whatif'))
                        elif helices[-1].source == 'uniprot':
                            section.add(Text('structure', 'helix_uniprot'))
                        elif helices[-1].source == 'reprof':
                            section.add(Text('structure', 'helix_reprof'))
                        section.add(Text('structure', 'helix_unfavourable_mut'))

            # XXX: Using first feature. See Issue #80
            proline_mutations = self._job.find_features(pos, 'PROLINE_MUTATION')
            if proline_mutations:
                if proline_mutations[0]['value'] > 0.5:
                    section.add(Text('structure', 'proline_stabelisation'))
                else:
                    section.add(Text('structure', 'proline_inflexible'))

        return section

    def _process_glycine_effect(self, section):
        wld = self._job.wildtype
        mut = self._job.mutant

        if wld.letter == 'G':
            section.add(Text('structure', 'glycine_flexible'))

        if mut.letter == 'G':
            section.add(Text('structure', 'glycine_introduced'))

        return section

    def _process_secondary_structure(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        # XXX: Using first feature after reverse sorting. See Issue #80
        # TODO: Why sort in reverse by source?
        helices = self._job.find_features(pos, 'HELIX')
        helices.sort(reverse=True, key=lambda x: x.source)
        helix = helices[0] if helices else None

        strands = self._job.find_features(pos, 'STRAND')
        strands.sort(reverse=True, key=lambda x: x.source)
        strand = strands[0] if strands else None

        turns = self._job.find_features(pos, 'TURN')
        turns.sort(reverse=True, key=lambda x: x.source)
        turn = turns[0] if turns else None

        if helix:
            if mut.letter == 'P':
                # XXX: Using last feature. See Issue #80
                # TODO: This is slightly different to 3d structure version
                #       because of sorting in reverse.
                # TODO: Condition was residue.in_structural_element
                h_pos = (pos - helix['beg']) + 1
                if h_pos >= 1 and h_pos <= 3:
                    proline_mutations = self._job.find_features(
                        pos, 'PROLINE_MUTATION')
                    if proline_mutations and proline_mutations[0]['score'] > 0.5:
                        section.add(Text('structure', 'helix_proline_stabelise'))
                else:
                    if helix.source == 'whatif':
                        section.add(Text('structure', 'helix_whatif'))
                    elif helix.source == 'uniprot':
                        section.add(Text('structure', 'helix_uniprot'))
                    elif helix.source == 'reprof':
                        section.add(Text('structure', 'helix_reprof'))
                    section.add(Text('structure', 'helix_proline_mut'))
                    section.add(Image('images/proline_in_helix.jpg'))
            elif wld.letter in 'AMELK' and not mut.letter in 'AMELK':
                # TODO: More descriptive condition (above): what is it checking?
                if helix.source == 'whatif':
                    section.add(Text('structure', 'helix_whatif'))
                elif helix.source == 'uniprot':
                    section.add(Text('structure', 'helix_uniprot'))
                elif helix.source == 'reprof':
                    section.add(Text('structure', 'helix_reprof'))
                section.add(Text('structure', 'helix_unfavourable_mut'))
        elif strand:
            if wld.letter in 'VITWYF' and mut.letter not in 'VITWYF':
                if strand.source == 'whatif':
                    section.add(Text('structure', 'strand_whatif'))
                elif strand.source == 'uniprot':
                    section.add(Text('structure', 'strand_uniprot'))
                elif strand.source == 'reprof':
                    section.add(Text('structure', 'strand_reprof'))
        elif turn:
            if wld.letter in 'DGPNS' and mut.letter not in 'DGPNS':
                if turn.source == 'whatif':
                    section.add(Text('structure', 'turn_whatif'))
                elif turn.source == 'uniprot':
                    section.add(Text('structure', 'turn_uniprot'))
                elif turn.source == 'reprof':
                    section.add(Text('structure', 'turn_reprof'))
        return section
