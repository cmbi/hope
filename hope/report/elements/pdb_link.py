from hope.report.elements import Link
import requests


class PdbLink(Link):
    url_base = "https://www.rcsb.org/structure/"

    def __init__(self, pdb_id):
        url = PdbLink.url_base + pdb_id
        super(self.__class__, self).__init__(pdb_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)


class AFPdbLink(Link):
    url_base = "https://alphafold.ebi.ac.uk/entry/"

    def __init__(self, pdb_id):
        # pdb_id = 12345-F1, so really is af ID. For the link to work -F(x) needs to go
        af_id = pdb_id.split("-")
        url = AFPdbLink.url_base + af_id[0]
        super(self.__class__, self).__init__(pdb_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)


class CheckLink(object):
    @staticmethod
    def checkaflink(ac_code):
        # When a protein is longer than 2700aa there will be no page for it on
        # the database website because of the separate pdb files.
        # This function checks if the page works.
        url_base = "https://alphafold.ebi.ac.uk/api/prediction/"

        # pdb_id = 12345-F1. For the link to work -F(x) needs to go
        af_id = ac_code.split("-")
        url = url_base + af_id[0]

        r = requests.get(url, timeout=5)
        if r.status_code != 404:
            return True
