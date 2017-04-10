class Table(object):
    def __init__(self):
        self._header = []
        self._rows = []

    @property
    def header(self):
        return self._header

    @property
    def rows(self):
        return self._rows

    def set_header(self, elements):
        self._header = elements

    def add_row(self, elements):
        if len(elements) != len(self._header):
            raise ValueError('Row must be the same length as the header')
        self._rows.append(elements)

    def render(self, renderer):
        return renderer.render_table(self)

