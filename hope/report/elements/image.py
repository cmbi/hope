class Image(object):
    def __init__(self, uri):
        self._uri = uri

    @property
    def uri(self):
        return self._uri

    def render(self, renderer):
        return renderer.render_image(self)
