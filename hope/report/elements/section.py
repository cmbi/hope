class Section(object):
    def __init__(self, title):
        self._title = title
        self._score = 0
        self._elements = []

    @property
    def title(self):
        return self._title

    @property
    def score(self):
        return self._score

    @property
    def elements(self):
        return self._elements

    def add(self, element):
        if not hasattr(element, 'render'):
            raise ValueError('Element must have a render function')
        self._elements.append(element)

    def adjust_score(self, change):
        self._score += change

    def empty(self):
        return len(self._elements) == 0

    def render(self, renderer):
        return renderer.render_section(self)
