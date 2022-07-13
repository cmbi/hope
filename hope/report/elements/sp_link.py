from hope.report.elements import Link


class SpLink(Link):
    url_base = "https://www.uniprot.org/uniprot/"

    def __init__(self, swissprot_id):
        url = SpLink.url_base + swissprot_id
        super(self.__class__, self).__init__(swissprot_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)
