class LoadingImage(object):
    def __init__(self, uri, context='static'):
        self._uri = uri
        self._context = context

    @property
    def uri(self):
        return self._uri

    @property
    def context(self):
        return self._context

    def render(self, renderer):
        return renderer.render_loading_image(self)
