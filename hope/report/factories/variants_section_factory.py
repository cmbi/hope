from hope.report.elements import *


class VariantsSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Variants")

        section = self._process_sequence_vars(section)
        section = self._process_expasys(section)
        section = self._process_splices(section)
        section = self._process_mutagens(section)
        section = self._process_conflicts(section)
        section = self._process_unsure_residues(section)
        section = self._process_metarnn_mutants(section)

        return section

    def _process_sequence_vars(self, section):
        pos = self._job.user_position
        mut = self._job.mutant

        variants = self._job.find_features(pos, 'SEQUENCE_VARIANT')
        variant = None
        for f in variants:
            if f.metadata['variation'] == mut.letter:
                variant = f
                break

        if not variant:
            for v in variants:
                p1 = Paragraph()
                p1.add(Text('variant', 'seq_var_non_matching',
                            v.metadata['variation']))
                if v.metadata['note']:
                    p1.add(Text('variant', 'mutant_annotation',
                                     v.metadata['note']))
                if v.pos_beg != v.pos_end:
                    p1.add(Text('variant', 'larger_variant'))
                section.add(p1)
        else:
            p1 = Paragraph()
            p1.add(Text('variant', 'seq_var_matching'))
            if variant.metadata['feature_id']:
                url = 'https://www.expasy.org/cgi-bin/variant_pages/get-sprot-variant.pl?' + variant.metadata['feature_id']
                p1.add(Text('variant', 'see_expasy'))
                p1.add(Link(variant.metadata['feature_id'], url))
            if variant.metadata['note']:
                p1.add(Text('variant', 'mutant_annotation',
                                 variant.metadata['note']))
            if variant.pos_beg != variant.pos_end:
                p1.add(Text('variant', 'larger_variant'))
            section.add(p1)

        return section

    def _process_expasys(self, section):
        pos = self._job.user_position
        mut = self._job.mutant

        expasys = self._job.find_features(pos, 'EXPASY_VARIANT')
        expasy = None
        for f in expasys:
            if f.metadata['variation'] == mut.letter:
                expasy = f
                break

        if not expasy:
            for variant in expasys:
                if not variant.metadata['mutant']:
                    section.add(Text('variant', 'non_match', 'missing'))
                else:
                    section.add(Text('variant', 'non_match', variant.metadata['mutant'].name))

                if variant.metadata['note']:
                    section.add(Text('variant', 'mutant_annotation', variant.metadata['note']))
                if variant.metadata['beg'] != variant.metadata['end']:
                    section.add(Text('variant', 'larger_variant'))
        else:
            if expasy.metadata['note'] == '':
                section.add(Text('variant', 'mutant_matches_variant',
                                 'undefined effect'))
            else:
                section.add(Text('variant', 'mutant_matches_variant',
                                 expasy.metadata['note']))

            url = 'https://www.expasy.org/cgi-bin/variant_pages/get-sprot-variant.pl?' + expasy.metadata['feature_id']
            section.add(Text('variant', 'see_expasy'))
            section.add(Link(expasy.metadata['feature_id'], url))

            if expasy.metadata['severity'] == 'UNCLASSIFIED':
                section.add(Text('variant', 'severity_unknown'))
            else:
                section.add(Text('variant', 'severity', expasy.metadata['severity']))

            if expasy.pos_beg != expasy.pos_end:
                section.add(Text('variant', 'larger_variant'))
        return section

    def _process_splices(self, section):
        pos = self._job.user_position
        mut = self._job.mutant

        splices = self._job.find_features(pos, 'EXPASY_VARIANT')

        if splices:
            section.add(Text('variant', 'splice'))
            for splice in splices:
                section.add(String(splice.metadata['note']))
        return section

    def _process_mutagens(self, section):
        pos = self._job.user_position
        mut = self._job.mutant

        mutagens = self._job.find_features(pos, 'MUTAGEN')
        mutagen = None
        for f in mutagens:
            if f.metadata['variation'] == mut.letter or f.metadata['variation'] is not None and mut.letter in f.metadata['variation'].split(','):
                mutagen = f
                break

        if not mutagen:
            for m in mutagens:
                section.add(Text('variant', 'mutagen_non_matching',
                                 m.metadata['variation'], m.metadata['note']))
        else:
            section.add(Text('variant', 'mutagen_matching', mutagen.metadata['note']))
        return section

    def _process_conflicts(self, section):
        pos = self._job.user_position
        mut = self._job.mutant

        conflicts = self._job.find_features(pos, 'SEQUENCE_CONFLICT')
        conflict = None
        for c in conflicts:
            if c.metadata['variation'] == mut.letter:
                conflict = c
                break

        if not conflict:
            for c in conflicts:
                if 'mutant' in c.metadata and c.metadata['mutant'] == '':
                    section.add(Text('variant', 'mutant_unmappable'))

                    if c.metadata['references']:
                        url = 'https://dx.doi.org/' + c.metadata['references']
                        section.add(String('DOI:'))
                        section.add(Link(c.metadata['references'], url))

                    if c.pos_beg != c.pos_end:
                        section.add(Text('variant', 'larger_variant'))
        else:
            section.add(Text('variant', 'mutant_matches_conflict',
                             conflict.metadata['note']))
            if conflict.metadata['references']:
                url = 'https://dx.doi.org/' + conflict.metadata['references']
                section.add(String('DOI:'))
                section.add(Link(conflict.metadata['references'], url))

            if conflict.pos_beg != conflict.pos_end:
                section.add(Text('variant', 'larger_variant'))

        return section

    def _process_unsure_residues(self, section):
        pos = self._job.user_position

        # XXX: Using first feature. See Issue #80
        u_residues = self._job.find_features(pos, 'UNSURE_RESIDUES')
        if u_residues:
            section.add(Text('variant', 'unsure', u_residues[0].metadata['note']))
        return section

    def _process_metarnn_mutants(self, section):

        pos = self._job.user_position
        mut = self._job.mutant

        features = self._job.find_features(pos, 'METARNN_SCORE')
        for feature in features:
            if feature.metadata['mutant'] == mut.letter:

                score = feature.metadata['score']

                section.add(Text('variant', 'metarnn_score', score))

                p1 = Paragraph()
                p2 = Paragraph()
                section.add(p1)
                section.add(p2)
                p1.add(Link("Link to MetaRNN website", "http://www.liulab.science/metarnn.html"))
                p2.add(Link("Link to dbNSFP website", "http://database.liulab.science/dbNSFP"))

                break

        return section

    def _process_mutpred2_mutants(self, section):

        pos = self._job.user_position
        mut = self._job.mutant

        annotated = False

        score_features = self._job.find_features(pos, 'MUTPRED2_SCORE')
        for feature in score_features:
            if feature.metadata['mutant'] == mut.letter:
                score = feature.metadata['score']

                section.add(Text('variant', "mutpred2_score", score))
                annotated = True
                break  # only one score

        mechanisms = self._job.find_features(pos, 'MUTPRED2_MECHANISM')
        for mechanism in mechanisms:
            if mechanism.metadata['mutant'] == mut.letter:
                info = mechanism.metadata['info']
                probability = mechanism.metadata['probability']

                if len(info) > 0:
                    p = Paragraph()
                    p.add(String(f"MutPred2 predicts: {info} with p={probability}"))
                    section.add(p)
                    annotated = True

        if annotated:
            section.add(Link("Link to MutPred website", "http://mutpred.mutdb.org/about.html"))

        return section
