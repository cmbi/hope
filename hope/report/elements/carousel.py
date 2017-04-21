class CarouselSlide(object):
    def __init__(self, name):
        self._elements = []
        self._name = name

    @property
    def elements(self):
        return self._elements

    @property
    def name(self):
        return self._name

    def add(self, element):
        if not hasattr(element, 'render'):
            raise ValueError('Element must have a render function')
        self._elements.append(element)

    def render(self, renderer):
        return renderer.render_carousel_slide(self)


class Carousel(object):
    def __init__(self):
        self._slides = []

    @property
    def slides(self):
        return self._slides

    def add(self, slide):
        if type(slide) != CarouselSlide:
            raise ValueError('Slide must be a carousel slide')
        self._slides.append(slide)

    def render(self, renderer):
        return renderer.render_carousel(self)
