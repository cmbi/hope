from hope.models import AminoAcid
from hope.report.elements import *


class AminoAcidSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section('Amino Acids')

        wld = self._job.wildtype
        mut = self._job.mutant
        pos = self._job.user_position

        p1 = Paragraph()
        p1.add(Text('amino_acid', 'info', wld.name, mut.name, pos))
        section.add(p1)

        p2 = Paragraph()
        p2.add(Text('amino_acid', 'figure'))
        section.add(p2)

        p3 = Paragraph()
        p3.add(Image('images/aa/' + wld.code.lower() + '.jpg'))
        p3.add(Image('images/mutation_arrow.png'))
        p3.add(Image('images/aa/' + mut.code.lower() + '.jpg'))
        section.add(p3)

        p4 = Paragraph()
        if wld.different_to(mut):
            p4.add(Text('amino_acid', 'differences'))

            if mut.size < wld.size:
                p4.add(Text('amino_acid', 'smaller'))
            elif mut.size > wld.size:
                p4.add(Text('amino_acid', 'bigger'))

            if wld.charge != mut.charge:
                p4.add(Text('amino_acid', 'charge',
                            wld.charge.name, mut.charge.name))

            if wld.hydrophobicity.value != mut.hydrophobicity.value:
                if wld != AminoAcid.GLYCINE or mut != AminoAcid.GLYCINE:
                    if wld.hydrophobicity.value > mut.hydrophobicity.value:
                        p4.add(Text('amino_acid', 'wld_more_hydrophobic'))
                    else:
                        p4.add(Text('amino_acid', 'mut_more_hydrophobic'))

            if mut == AminoAcid.SELENOCYSTEINE or mut == AminoAcid.PYRROLYSINE:
               p4.add(Text('amino_acid', 'unnatural_mutant'))
            section.add(p4)

        p5 = Paragraph()
        p5.add(Text('amino_acid', 'explain_report'))
        section.add(p5)

        return section
