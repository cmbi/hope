from hope.report.elements import *

class CitationSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Citation")

        p1 = Paragraph()
        p1.add(String("Please use the following citation when " + \
                      "referencing the results in your report:"))
        section.add(p1)

        p2 = Paragraph()
        p2.add(String("Protein structure analysis of mutations " + \
                      "causing inheritable diseases. An " + \
                      "e-Science approach with life scientist " + \
                      "friendly interfaces."))
        section.add(p2)

        p3 = Paragraph()
        p3.add(String("BMC Bioinformatics. 2010 Nov 8;11(1):548. DOI:"))
        p3.add(Link("10.1186/1471-2105-11-548.",
                         "http://dx.doi.org/10.1186/1471-2105-11-548"))
        p3.add(String("PubMed:"))
        p3.add(Link("21059217.",
                    "http://www.ncbi.nlm.nih.gov/pubmed/21059217"))
        section.add(p3)

        return section
