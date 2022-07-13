import codecs
from configparser import SafeConfigParser


class Text(object):
    ini = SafeConfigParser()
    path = "hope/report/content_text.ini"
    ini.read_file(codecs.open(path, 'r', 'utf8'))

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

