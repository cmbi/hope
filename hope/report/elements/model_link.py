from flask import url_for

from hope.report.elements import Link


class ModelLink(Link):
    def __init__(self, report_id):
        url = url_for('report.get_model', report_id=report_id)
        super(self.__class__, self).__init__("%s.pdb" % report_id, url)

    def render(self, renderer):
        # Doesn't require a concrete renderer method in the renderer
        return super(self.__class__, self).render(renderer)
