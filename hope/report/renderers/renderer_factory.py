class RendererFactory(object):
    def __init__(self):
        self._renderers = {}

    def register_renderer(self, renderer_type, renderer):
        self._renderers[renderer_type] = renderer

    def get_renderer_types(self):
        return self._renderers.keys()

    def get_renderer(self, renderer_type):
        if renderer_type not in self._renderers.keys():
            raise ValueError("Renderer type '{}' unknown".format(renderer_type))
        return self._renderers[renderer_type]
