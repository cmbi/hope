from hope.report.elements import *

class DomainsSectionFactory(object):
    # TODO: Factor out duplicate feature gathering

    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Domains")

        section = self._process_interpro(section)
        section = self._process_spatial(section)

        return section

    def _process_interpro(self, section):
        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        url_base = 'http://www.ebi.ac.uk/interpro/entry/{}'

        processed = []
        interpros = self._job.find_features(pos, 'INTERPRO')
        for interpro in interpros:
            p1 = Paragraph()

            # Skip duplicate accession codes
            if interpro.metadata['ac_code'] in processed: continue
            processed.append(interpro.metadata['ac_code'])

            p1.add(Text('domains', 'hasdomain'))
            url = url_base.format(interpro.metadata['ac_code'])
            p1.add(String(interpro.metadata['note'].title()))
            p1.add(Link(interpro.metadata['ac_code'], url))

            if interpro.metadata['note'] == 'SH2 motif':
                p1.add(Text('domains', 'sh2'))

            if 'Cadherin' in interpro.metadata['note']:
                p1.add(Text('domains', 'cadherin'))

            if 'Immunoglobulin' in interpro.metadata['note']:
                p1.add(Text('domains', 'immunoglobulin'))
            section.add(p1)

            # Process GO terms
            if interpro.metadata['go_terms']:
                p2 = Paragraph()
                p2.add(Text('domains', 'go_intro'))
                section.add(p2)

                parent_terms = []
                p3 = Paragraph()
                l1 = List()
                for go_term in interpro.metadata['go_terms']:
                    p = Paragraph()
                    p.add(String(go_term['name'].title()))
                    url = url_base.format(go_term['id'])
                    p.add(Link(go_term['id'], url))
                    l1.add(p)
                    parent_terms.extend(go_term['interesting_parents'])
                p3.add(l1)
                section.add(p3)

                if parent_terms:
                    p4 = Paragraph()
                    p4.add(Text('domains', 'go_parents'))
                    section.add(p4)

                    p5 = Paragraph()
                    l2 = List()
                    for parent_term in parent_terms:
                        p = Paragraph()
                        p.add(String(parent_term['name'].title()))
                        url = url_base.format(parent_term['id'])
                        p.add(Link(parent_term['id'], url))
                        l2.add(p)
                    section.add(l2)
        return section

    def _process_spatial(self, section):
        """
        Check whether the mutated residue is located on the surface where it
        can directly disturb binding.
        """

        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        spatials = self._job.find_features(pos, 'SPATIAL')
        res_function = self._get_residue_function(pos)
        touched_domains = self._get_touched_domains(pos)

        if touched_domains:
            for td in touched_domains:
                p = Paragraph()
                # Create the key for the report text.
                if td not in ['activity', 'binding', 'inhibitor', 'regulator']:
                    td = 'other'
                text_key = "{}_{}".format(res_function, td)
                p.add(Text('domains', text_key))
                section.add(p)
        else:
            solvents = self._job.find_features(pos, 'SOLVENT_ACCESS')
            p = Paragraph()
            if solvents:
                if self._residue_is_buried(pos):
                    text_key = "buried_{}".format(res_function)
                else:
                    text_key = "notburied_{}".format(res_function)
                p.add(Text('domains', text_key))

                # XXX: Using first feature. See Issue #80
                if solvents[0].source == 'reprof':
                    p.add(Text('domains', 'reprof'))
            else:
                if res_function != 'unknown':
                    text_key = "nonsolvent_{}".format(res_function)
                    p.add(Text('domains', text_key))
            section.add(p)
        return section

    def _residue_is_buried(self, pos):
        # XXX: This funcion return None in some cases, which isn't very truthy.
        _log.debug("Checking if {} is buried".format(pos))

        amino_acid = self._job.get_residue(pos).amino_acid

        # XXX: Using first feature. See Issue #80
        paos = self._job.find_features(pos, 'PDB_ACCESS_CHAINONLY')
        pao_feature = paos[0] if paos else None

        if pao_feature:
            accessibility = pao_feature['score']

            if amino_acid.code in ['ALA', 'GLY']:
                return accessibility <= 4.5
            elif amino_acid.code in ['CYS', 'SER']:
                return accessibility <= 6.5
            elif amino_acid.code in ['PRO', 'VAL']:
                return accessibility <= 7.0
            elif amino_acid.code in ['THR']:
                return accessibility <= 7.5
            elif amino_acid.code in ['ASN', 'ASP']:
                return accessibility <= 8.0
            elif amino_acid.code in ['ILE', 'LEU', 'MET']:
                return accessibility <= 9.0
            elif amino_acid.code in ['HIS', 'LYS', 'ARG']:
                return accessibility <= 10.0
            elif amino_acid.code in ['GLN', 'GLU']:
                return accessibility <= 11.0
            elif amino_acid.code in ['TYR', 'PHE']:
                return accessibility <= 12.0
            elif amino_acid.code in ['TRP']:
                return accessibility <= 15.0
            else:
                assert False
        else:
            # Retrieve the accessibility data
            # XXX: Using first feature. See Issue #80
            solvents = self._job.find_features(pos, 'SOLVENT_ACCESS')
            sa_feature = solvents[0] if solvents else None
            if sa_feature is None:
                return None

            if sa_feature.source == 'whatif':
                # If the accessibility is less then 25 square Angstrom (WhatIf
                # scale) the residue is buried
                return sa_feature.metadata['score'] <= 25.0
            elif sa_feature.metadata['source'] == 'reprof':
                # If the accessibility is less then 50 on the DAS scale the
                # residue is buried
                return sa_feature.metadata['score'] <= 50.0
            else:
                return None

    def _get_residue_function(self, pos):
        # XXX: This function takes the last function it finds. It loops through
        #      all terms, taking whatever the last one is.
        domains = self._job.find_features(pos, 'INTERPRO')

        function = 'unknown'
        if domains:
            # Check domain function from GO terms
            # Gather all direct GO annotations and GO-parents for this residue.
            go_annotations = []
            for domain in domains:
                go_annotations.extend(domain.metadata['go_terms'])
                for term in domain.metadata['go_terms']:
                    go_annotations.extend(term['interesting_parents'])

            for term in go_annotations:
                if 'activity' in term['name']:
                    function = 'activity'
                elif 'regulator' in term['name']:
                    function = 'regulator'
                elif 'inhibitor' in term['name']:
                    function = 'inhibitor'
                elif 'binding' in term['name']:
                    function = 'binding'
        return function

    def _get_touched_domains(self, pos):
        domains = []

        interpros = self._job.find_features(pos, 'INTERPRO')
        spatials = self._job.find_features(pos, 'SPATIAL')
        for spatial in spatials:
            pos_to = spatial.pos_to
            domains = filter(
                lambda f: pos_to >= f.pos_beg and pos_to <= f.pos_end, interpros
            )

        #_log.debug("Found {} unique contacted domains".format(len(domains)))

        result = []
        for td in domains:
            go_terms = td.metadata['go_terms']

            for gt in go_terms:
                if gt['interesting_parents']:
                    go_terms.extend(gt['interesting_parents'])

                category = 'unknown'
                if 'activity' in gt['name']:
                    category = 'activity'
                elif 'regulator' in gt['name']:
                    category = 'regulator'
                elif 'inhibitor' in gt['name']:
                    category = 'inhibitor'
                elif 'binding' in gt['name']:
                    category = 'binding'
                result.append(category)
        return list(set(result))
