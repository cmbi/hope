from hope.report import elements as el


class MotifsSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = el.Section("Motifs")

        pos = self._job.user_position

        slims = self._job.find_features(pos, 'SLIM')
        annotated_slims = [f for f in slims
                           if f.metadata['wild_status'] in ['4']]
        predicted_slims = [f for f in slims
                           if f.metadata['wild_status'] in ['0', '1', '2', '3']]

        if annotated_slims:
            p = el.Paragraph()
            p.add(el.String('The following motifs are annotated at this position:'))
            section.add(p)
            for slim in annotated_slims:
                p = el.Paragraph()
                p.add(el.String(slim.metadata['class']))
                url = "http://elm.eu.org/elms/" + slim.metadata['name']
                p.add(el.Link(slim.metadata['name'], url))
                if slim.metadata['mutant_status'] != slim.metadata['wild_status']:
                    p.add(el.String('The motif is damaged by the mutation.'))
                else:
                    p.add(el.String('The motif is not damaged by the mutation.'))
                section.add(p)

        if predicted_slims:
            p = el.Paragraph()
            p.add(el.String('The following motifs are predicted at this position:'))
            section.add(p)
            for slim in predicted_slims:
                p = el.Paragraph()
                p.add(el.String(slim.metadata['class']))
                url = "http://elm.eu.org/elms/" + slim.metadata['name']
                p.add(el.Link(slim.metadata['name'], url))
                if slim.metadata['mutant_status'] != slim.metadata['wild_status']:
                    p.add(el.String('The motif is damaged by the mutation.'))
                else:
                    p.add(el.String('The motif is not damaged by the mutation.'))
                section.add(p)

        mutpred_motifs = self._job.find_features(pos, 'MUTPRED2_MOTIF')

        if len(mutpred_motifs) > 0:
            p = el.Paragraph()
            p.add(el.String('Mutpred2 predicts the following about the motifs at this position:'))
            section.add(p)

            for mutpred_motif in mutpred_motifs:

                p = el.Paragraph()
                p.add(el.String(mutpred_motif.metadata['info']))
                section.add(p)

                break  # only one motif

            section.add(el.Link("Link to MutPred website", "http://mutpred.mutdb.org/about.html"))

        return section
