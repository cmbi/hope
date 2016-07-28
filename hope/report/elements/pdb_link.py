from hope.report.elements import Link


class PdbLink(Link):
    url_base = "http://pdb.rcsb.org/pdb/explore/explore.do?structureId="

    def __init__(self, pdb_id):
        url = PdbLink.url_base + pdb_id
        super(self.__class__, self).__init__(pdb_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)
