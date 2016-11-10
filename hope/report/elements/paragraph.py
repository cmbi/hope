class Paragraph(object):
    def __init__(self):
        self._elements = []

    @property
    def elements(self):
        return self._elements

    def add(self, element):
        if not hasattr(element, 'render'):
            raise ValueError('Element must have a render function')
        self._elements.append(element)

    def render(self, renderer):
        return renderer.render_paragraph(self)
