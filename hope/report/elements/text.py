import codecs
from ConfigParser import SafeConfigParser


class Text(object):
    # TODO: hardcoded path
    # Use codecs so we can force utf-8 reading.
    ini = SafeConfigParser()
    path = '/home/jon/projects/jonblack/hope-flask/hope/report/content_text.ini'
    ini.readfp(codecs.open(path, 'r', 'utf8'))

    def __init__(self, section, option, *args):
        self._section = section
        self._option = option
        self._args = args

    @property
    def text(self):
        text = Text.ini.get(self._section, self._option)
        if len(self._args) > 0:
            text = text.format(*self._args)
        return text

    def render(self, renderer):
        return renderer.render_text(self)

