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

    def set_header(self, cells):
        self._header = cells

    def add_row(self, cells):
        if len(cells) != len(self._header):
            raise ValueError('Row must be the same length as the header')
        self._rows.append(cells)

    def render(self, renderer):
        return renderer.render_table(self)


class TableCell(object):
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
        return renderer.render_table_cell(self)
