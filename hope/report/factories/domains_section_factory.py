#from hope.report.elements import *
from hope.report import elements as el


class DomainsSectionFactory(object):
    # TODO: Factor out duplicate feature gathering

    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = el.Section("Domains")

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
            # Skip duplicate accession codes
            if interpro.metadata['ac_code'] in processed: continue
            processed.append(interpro.metadata['ac_code'])

            p1 = el.Paragraph()
            p1.add(el.Text('domains', 'hasdomain'))
            url = url_base.format(interpro.metadata['ac_code'])
            p1.add(el.String(interpro.metadata['note'].title()))
            p1.add(el.Link(interpro.metadata['ac_code'], url))

            if interpro.metadata['note'] == 'SH2 motif':
                p1.add(el.Text('domains', 'sh2'))

            if 'Cadherin' in interpro.metadata['note']:
                p1.add(el.Text('domains', 'cadherin'))

            if 'Immunoglobulin' in interpro.metadata['note']:
                p1.add(el.Text('domains', 'immunoglobulin'))
            section.add(p1)

            # Process GO terms
            if interpro.metadata['go_terms']:
                p2 = el.Paragraph()
                p2.add(el.Text('domains', 'go_intro'))
                section.add(p2)

                parent_terms = []
                p3 = el.Paragraph()
                l1 = el.List()
                for go_term in interpro.metadata['go_terms']:
                    p = el.Paragraph()
                    p.add(el.String(go_term['name'].title()))
                    url = url_base.format(go_term['id'])
                    p.add(el.Link(go_term['id'], url))
                    l1.add(p)
                    parent_terms.extend(go_term['interesting_parents'])
                p3.add(l1)
                section.add(p3)

                if parent_terms:
                    p4 = el.Paragraph()
                    p4.add(el.Text('domains', 'go_parents'))
                    section.add(p4)

                    p5 = el.Paragraph()
                    l2 = el.List()
                    for parent_term in parent_terms:
                        p = el.Paragraph()
                        p.add(el.String(parent_term['name'].title()))
                        url = url_base.format(parent_term['id'])
                        p.add(el.Link(parent_term['id'], url))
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
                p = el.Paragraph()
                # Create the key for the report el.Text.
                if td not in ['activity', 'binding', 'inhibitor', 'regulator']:
                    td = 'other'
                el.Text_key = "{}_{}".format(res_function, td)
                print(el.Text_key)
                p.add(el.Text('domains', el.Text_key))
                section.add(p)
        else:
            solvents = self._job.find_features(pos, 'SOLVENT_ACCESS')
            p = el.Paragraph()
            if solvents:
                if self._job.is_residue_buried(pos):
                    el.Text_key = "buried_{}".format(res_function)
                else:
                    el.Text_key = "notburied_{}".format(res_function)
                p.add(el.Text('domains', el.Text_key))

                # XXX: Using first feature. See Issue #80
                if solvents[0].source == 'reprof':
                    p.add(el.Text('domains', 'reprof'))
                section.add(p)
            else:
                if res_function != 'unknown':
                    el.Text_key = "nonsolvent_{}".format(res_function)
                    p.add(el.Text('domains', el.Text_key))
                    section.add(p)
        return section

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

    # TODO: This is duplicated in frontend/reports/models.py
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
                if 'interesting_parents' in gt:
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
