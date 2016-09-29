class Link(object):
    def __init__(self, text, url):
        self._text = text
        self._url = url

    @property
    def text(self):
        return self._text

    @property
    def url(self):
        return self._url

    def render(self, renderer):
        return renderer.render_link(self)

