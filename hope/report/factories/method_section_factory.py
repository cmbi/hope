from hope.models import BlastHit
from hope.report.elements import *


class MethodSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Method")
        p1 = Paragraph()

        structure = self._job.get_structure()
        model = self._job.get_model()
        su_blast_hit = self._job.get_blast_hit('swissprot')

        if structure:
            p1.add(Text('method', 'structure'))
            p1.add(Text('method', 'pdb'))
            p1.add(PdbLink(structure['ac_code']))
            if su_blast_hit:
                p1.add(Text('method', 'uniprot_annotation'))
                p1.add(SpLink(su_blast_hit.ac_code))
        elif model:
            if model['file_path']:
                p1.add(Text('method', 'model'))

                hit_id = model['template']['identity']
                req_id = model['template']['required_identity']
                if hit_id >= (req_id - 5) and hit_id < req_id:
                    p1.add(Text('method', 'low_identity'))

                p1.add(Text('method', 'template'))
                p1.add(PdbLink(model['template']['ac_code']))

                p1.add(Text('method', 'link_model'))
                p1.add(ModelLink(self._job.report_id))
            else:
                p1.add(Text('method', 'no_structure_or_model'))

            if su_blast_hit:
                p1.add(Text('method', 'uniprot'))
                p1.add(SpLink(su_blast_hit.ac_code))
        else:
            p1.add(Text('method', 'no_structure_or_model'))
            if su_blast_hit:
                p1.add(Text('method', 'uniprot'))
                p1.add(SpLink(su_blast_hit.ac_code))

        p1.add(Text('method', 'method'))
        section.add(p1)

        return section
