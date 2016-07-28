from hope.report.elements import *

class MotifsSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Motifs")

        pos = self._job.position

        # TODO: What does it mean when a SLIM has a wild_status of 4?
        # TODO: Why is the wild_status a string represenation of a number?
        slims = self._job.find_features(pos, 'SLIM')
        annotated_slims = filter(lambda f: f['wild_status'] in ['4'], slims)
        predicted_slims = filter(lambda f: f['wild_status'] in ['0', '1', '2', '3'], slims)

        if list(annotated_slims):
            section.add(String('The following motifs are annotated at this position:'))
            for slim in slims:
                section.add(String(slim['class']))
                url = "http://elm.eu.org/elms/" + slim['name']
                section.add(Link(slim['name'], url))
                if slim['mutant_status'] != slim['wild_status']:
                    section.add(String('The motif is damaged by the mutation.'))
                else:
                    section.add(String('The motif is not damaged by the mutation.'))

        if list(predicted_slims):
            section.add(String('The following motifs are predicted at this position:'))
            for slim in predicted_slims:
                section.add(String(slim['class']))
                url = "http://elm.eu.org/elms/" + slim['name']
                section.add(Link(slim['name'], url))
                if slim['mutant_status'] != slim['wild_status']:
                    section.add(String('The motif is damaged by the mutation.'))
                else:
                    section.add(String('The motif is not damaged by the mutation.'))

        return section
