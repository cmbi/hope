from hope.models import BlastHit
from hope.report.elements import *


class MethodSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Method")
        p1 = Paragraph()

        pdb_blast_hit = self._job.get_blast_hit("pdb")
        su_blast_hit = self._job.get_blast_hit('swissprot')
        if pdb_blast_hit:
            if pdb_blast_hit.get_hit_type() == BlastHit.HitType.template:
                p1.add(Text('method', 'model'))
                # TODO: Find out what this is doing and make it a single
                # function in BlastHit.
                hit_id = pdb_blast_hit.get_identity()
                req_id = pdb_blast_hit.get_required_identity()
                if hit_id >= (req_id - 5) and hit_id < req_id:
                    p1.add(Text('method', 'low_identity'))
                p1.add(Text('method', 'template'))
                p1.add(PdbLink(pdb_blast_hit.get_accession_code()))
                su_blast_hit = self._job.get_blast_hit("swissprot")
                if su_blast_hit:
                    p1.add(Text('method', 'uniprot'))
                    p1.add(SpLink(su_blast_hit.get_accession_code()))
            elif pdb_blast_hit.get_hit_type() == BlastHit.HitType.structure:
                p1.add(Text('method', 'structure'))
                p1.add(Text('method', 'pdb'))
                p1.add(PdbLink(pdb_blast_hit.get_accession_code()))
                if su_blast_hit:
                    p1.add(Text('method', 'uniprot_annotation'))
                    p1.add(SpLink(su_blast_hit.get_accession_code()))
            else:
                raise ValueError("Unexpected BLAST hit type: '{}'".format(
                    pdb_blast_hit.get_hit_type()))
        else:
            p1.add(Text('method', 'no_structure'))
            if su_blast_hit:
                p1.add(Text('method', 'uniprot'))
                p1.add(SpLink(su_blast_hit.get_accession_code()))
        p1.add(Text('method', 'method'))
        section.add(p1)
        return section
