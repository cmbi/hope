class String(object):
    def __init__(self, string):
        self._string = string

    @property
    def text(self):
        return self._string

    def render(self, renderer):
        return renderer.render_string(self)
