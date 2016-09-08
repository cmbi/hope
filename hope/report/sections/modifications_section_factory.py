from hope.report.elements import *

class ModificationsSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Modifications")

        mut = self._job.mutant
        pos = self._job.position

        # TODO: What does it mean when a SLIM has a wild_status of 4?
        # TODO: Why is the wild_status a string represenation of a number?
        ptms = self._job.find_features(pos, 'PTM')
        annotated_ptms = filter(lambda f: f.metadata['wild_status'] in ['4'], ptms)
        predicted_ptms = filter(lambda f: f.metadata['wild_status'] in ['0', '1', '2', '3'], ptms)

        for ptm in annotated_ptms:
            if ptm.metadata['name'] == 'N-glycosylation' or \
               ptm.metadata['name'] == 'O-glycosylation':
                section.add(Text('modifications', 'annotated_site', ptm.metadata['name']))
            else:
                section.add(Text('modifications', 'annotated_modified', ptm.metadata['description']))

            section.add(Text('modifications', 'annotated_important'))

            # TODO: What does a mutant_status of 0 mean?
            # TODO: Why is it a string representation of a number?
            if ptm.metadata['mutant_status'] == '0':
                section.add(Text('modifications', 'annotated_disturb'))
            else:
                section.add(Text('modifications', 'annotated_mightnot_disturb'))

        for ptm in predicted_ptms:
            section.add(Text('modifications', 'predicted_kmad', ptm.metadata['name']))

            if ptm.metadata['name'] == 'phosphorylation':
                if mut.code in ['SER', 'THR', 'TYR']:
                    section.add(Text('modifications', 'predicted_phosphorylated_also'))
                else:
                    section.add(Text('modifications', 'predicted_phosphorylated_disturb'))
            elif ptm.metadata['mutant_status'] == '0':
                section.add(Text('modifications', 'predicted_disturb'))
            else:
                section.add(Text('modifications', 'predicted_mightnot_disturb'))

        return section
