class RendererFactory(object):
    def __init__(self):
        self._renderers = {}

    def register_renderer(self, report_type, renderer):
        self._renderers[report_type] = renderer

    def get_renderer_types(self):
        return list(self._renderers.keys())

    def get_renderer(self, report_type):
        if report_type not in list(self._renderers.keys()):
            raise ValueError("Unexpected report type '{}'".format(report_type))
        return self._renderers[report_type]
