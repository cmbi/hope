from hope.report.elements import *

class ActiveSiteSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section('Active Site')

        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        act_sites = self._job.find_features(pos, 'ACT_SITE')
        if act_sites:
            p1 = Paragraph()
            p1.add(Text('active_site', 'active_site'))
            section.add(p1)
        return section
