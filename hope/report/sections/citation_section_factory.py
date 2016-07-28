from hope.report.elements import *

class CitationSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Citation")

        section.add(String("Please use the following citation when " + \
                          "referencing the results in your report:"))
        section.add(String("Protein structure analysis of mutations " + \
                          "causing inheritable diseases. An " + \
                          "e-Science approach with life scientist " + \
                          "friendly interfaces."))
        section.add(String("BMC Bioinformatics. 2010 Nov 8;11(1):548. DOI:"))
        section.add(Link("10.1186/1471-2105-11-548.",
                         "http://dx.doi.org/10.1186/1471-2105-11-548"))
        section.add(String("PubMed:"))
        section.add(Link("21059217.",
                         "http://www.ncbi.nlm.nih.gov/pubmed/21059217"))

        return section
