import logging

import itertools

from hope.domain import aligner
from hope.report.elements import *


_log = logging.getLogger(__name__)

class ConservationSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section('Conservation')

        pos = self._job.user_position
        wld = self._job.wildtype
        mut = self._job.mutant

        hssp_profs = self._job.find_features(pos, 'PROFILE_HSSP')

        _log.debug("{} hssp profile features found at {}".format(len(hssp_profs), pos))

        hssp_prof_wt = None
        for f in hssp_profs:
            _log.debug("profile feature source {} with {}".format(f.source, f.metadata))

            if f.metadata['mutant'] == wld.letter:
                _log.debug("found profile mutant for {}".format(wld.letter))
                hssp_prof_wt = f
                break
            else:
                _log.debug("wilt-type {} didn't match profile mutant {}".format(wld.letter, f.metadata['mutant']))

        if hssp_prof_wt:
            hssp_prof_mt = None
            for f in hssp_profs:
                if f.metadata['mutant'] == mut.letter:
                    hssp_prof_mt = f
                    break

            p = Paragraph()
            if hssp_prof_wt.metadata['score'] == 100:
                _log.debug("adding text for full conservation")

                p.add(Text('conservation', 'conserved'))

                if self._blosum62(wld.letter, mut.letter) > 0:
                    p.add(Text('conservation', 'conserved_mutantsimilar'))
                else:
                    p.add(Text('conservation', 'conserved_mutantdifferent'))

            elif hssp_prof_wt.metadata['score'] > 75:
                _log.debug("adding text for high conservation")

                p.add(Text('conservation', 'veryconserved'))

                if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                    p.add(Text('conservation', 'veryconserved_mutantoccurs'))
                elif self._residue_by_blosum62(hssp_profs, wld, 0):
                    p.add(Text('conservation', 'veryconserved_similarmutantoccurs'))
                else:
                    p.add(Text('conservation', 'veryconserved_mutantoccursnever'))

            elif hssp_prof_wt.metadata['score'] < 50:
                _log.debug("adding text for not conserved")

                p.add(Text('conservation', 'notconserved'))

                if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 50:
                    p.add(Text('conservation', 'notconserved_mutantcommon'))
                elif self._residue_by_profile(hssp_profs, wld, 50):
                    p.add(Text('conservation', 'notconserved_othermutantcommon'))

                    if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                        p.add(Text('conservation', 'notconserved_mutantoccurs'))
                    else:
                        rbp = self._residue_by_profile(hssp_profs, wld, 50)
                        if self._blosum62(rbp, mut.letter) > 0:
                            p.add(Text('conservation', 'notconserved_similarmutantcommon'))
                        else:
                            p.add(Text('conservation', 'notconserved_differentmutantcommon'))
                elif hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                    p.add(Text('conservation', 'notconserved_mutantoccursinfrequent'))
                else:
                    p.add(Text('conservation', 'notconserved_mutantoccursnever'))
            else:
                _log.debug("adding text for medium conserved")

                # Remaining case which handles wildtype between 0.5 and 0.75
                # conservation scores.
                p.add(Text('conservation', 'mediumconserved'))

                if hssp_prof_mt and hssp_prof_mt.metadata['score'] > 0:
                    p.add(Text('conservation', 'mediumconserved_mutantoccurs'))
                elif self._residue_by_blosum62(hssp_profs, wld, 0):
                    p.add(Text('conservation', 'mediumconserved_similarmutant'))
                else:
                    p.add(Text('conservation', 'mediumconserved_mutantoccursnever'))
            section.add(p)

        if self._near_conserved_pos(90):
            _log.debug("adding text for conserved neighbour")

            p = Paragraph()
            p.add(Text('conservation', 'conservedneighbour'))
            section.add(p)

        return section

    def _blosum62(self, res1_letter, res2_letter):
        if res1_letter is None or res2_letter is None:
            return None
        return aligner.blosum62(res1_letter, res2_letter)

    def _residue_by_blosum62(self, features, wildtype, blosum62_val):
        for f in features:
            if f.metadata['mutant'] == wildtype.letter or \
               f.metadata['mutant'] == 'U' or \
               f.metadata['mutant'] == 'O':
                continue
            score = self._blosum62(f.metadata['mutant'], wildtype.letter)
            if score > blosum62_val:
                return True
        return False

    def _residue_by_profile(self, features, wildtype, profile_val):
        for f in features:
            if f.metadata['mutant'] == wildtype.letter:
                continue
            if f.metadata['score'] >= profile_val:
                return f.metadata['mutant']
        return None

    def _near_conserved_pos(self, min_conservation):
        pos = self._job.user_position

        hssp_profs_l = []
        if pos > 1:
            res_l = self._job.get_residue(pos - 1)
            hssp_profs_l = self._job.find_features(pos - 1, 'PROFILE_HSSP')
            hssp_profs_l = [f for f in hssp_profs_l
                            if f.metadata['mutant'] == res_l.amino_acid.letter]

        hssp_profs_r = []
        if pos < len(self._job.get_sequence('user').residues):
            res_r = self._job.get_residue(pos + 1)
            hssp_profs_r = self._job.find_features(pos + 1, 'PROFILE_HSSP')
            hssp_profs_r = [f for f in hssp_profs_r
                            if f.metadata['mutant'] == res_r.amino_acid.letter]

        features = itertools.chain(hssp_profs_l, hssp_profs_r)
        for f in features:
            if f.metadata['score'] >= min_conservation:
                return True
        return False
