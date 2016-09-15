from hope.report import elements as el


class MotifsSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = el.Section("Motifs")

        pos = self._job.position

        # TODO: What does it mean when a SLIM has a wild_status of 4?
        # TODO: Why is the wild_status a string represenation of a number?
        slims = self._job.find_features(pos, 'SLIM')
        annotated_slims = filter(lambda f: f.metadata['wild_status'] in ['4'], slims)
        predicted_slims = filter(lambda f: f.metadata['wild_status'] in ['0', '1', '2', '3'], slims)

        if list(annotated_slims):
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

        if list(predicted_slims):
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

        return section
