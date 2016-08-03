import itertools

from hope.frontend.functions import (blosum62, residue_by_profile,
                                     residue_by_blosum62)
from hope.report.elements import *


class ConservationSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section('Conservation')

        pos = self._job.position
        wld = self._job.wildtype
        mut = self._job.mutant

        hssp_profs = self._job.find_features(pos, 'PROFILE_HSSP')
        hssp_prof_wt = None
        for f in hssp_profs:
            if f.metadata['mutant'] == wld.letter:
                hssp_prof_wt = f
                break

        hssp_prof_mt = None
        for f in hssp_profs:
            if f.metadata['mutant'] == mut.letter:
                hssp_prof_mt = f
                break

        if hssp_prof_wt:
            if hssp_prof_wt.metadata['score'] == 100:
                section.add(Text('conservation', 'conserved'))

                if blosum62(wld.letter, mut.letter) > 0:
                    section.add(Text('conservation', 'conserved_mutantsimilar'))
                else:
                    section.add(Text('conservation', 'conserved_mutantdifferent'))
            elif hssp_prof_wt.metadata['score'] > 75:
                section.add(Text('conservation', 'veryconserved'))

                # XXX: Where does features come from? Bug in template too?
                if hssp_prof_mt and hssp_prof_mt['score'] > 0:
                    section.add(Text('conservation', 'veryconserved_mutantoccurs'))
                elif residue_by_blosum62('PROFILE_HSSP', wld, features, 0):
                    section.add(Text('conservation', 'veryconserved_similarmutantoccurs'))
                else:
                    section.add(Text('conservation', 'veryconserved_mutantoccursnever'))
            elif hssp_prof_wt.metadata['score'] < 50:
                section.add(Text('conservation', 'notconserved'))

                if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 50:
                    section.add(Text('conservation', 'notconserved_mutantcommon'))
                elif residue_by_profile(wld, hssp_profs, 50):
                    section.add(Text('conservation', 'notconserved_othermutantcommon'))

                    if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                        section.add(Text('conservation', 'notconserved_mutantoccurs'))
                    else:
                        rbp = residue_by_profile(wld, hssp_profs, 50)
                        if blosum62(rbp, mut.letter) > 0:
                            section.add(Text('conservation', 'notconserved_similarmutantcommon'))
                        else:
                            section.add(Text('conservation', 'notconserved_differentmutantcommon'))
                elif hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                    section.add(Text('conservation', 'notconserved_mutantoccursinfrequent'))
                else:
                    section.add(Text('conservation', 'notconserved_mutantoccursnever'))
            else:
                # Remaining case which handles wildtype between 0.5 and 0.75
                # conservation scores.
                section.add(Text('conservation', 'mediumconserved'))

                # XXX: Where does features come from? Bug in template too?
                if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                    section.add(Text('conservation', 'mediumconserved_mutantoccurs'))
                elif residue_by_blosum62('PROFILE_HSSP', wld, features, 0):
                    section.add(Text('conservation', 'mediumconserved_similarmutant'))
                else:
                    section.add(Text('conservation', 'mediumconserved_mutantoccursnever'))

        if self._near_conserved_pos(90):
            section.add(Text('conservation', 'conservedneighbour'))

        return section

    def _near_conserved_pos(self, min_conservation):
        pos = self._job.position

        res_l = self._job.get_residue(pos - 1)
        hssp_profs_l = self._job.find_features(pos - 1, 'PROFILE_HSSP')
        hssp_profs_l = filter(lambda f: f.metadata['mutant'] == res_l.amino_acid.letter,
                               hssp_profs_l)

        res_r = self._job.get_residue(pos + 1)
        hssp_profs_r = self._job.find_features(pos + 1, 'PROFILE_HSSP')
        hssp_profs_r = filter(lambda f: f.metadata['mutant'] == res_r.amino_acid.letter,
                               hssp_profs_r)

        features = itertools.chain(hssp_profs_l, hssp_profs_r)
        for f in features:
            if f.metadata['score'] >= min_conservation:
                return True
        return False
