class List(object):
    def __init__(self):
        self._items = []

    @property
    def items(self):
        return self._items

    def add(self, item):
        self._items.append(item)

    def render(self, renderer):
        return renderer.render_list(self)

