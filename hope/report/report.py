from enum import Enum


class Report(object):
    Type = Enum('Type', 'HTML')

    def __init__(self, job):
        self._job = job
        self._sections = []

    @property
    def sections(self):
        return self._sections

    def add_section(self, section):
        self._sections.append(section)

    def render(self, renderer):
        return renderer.render_report(self)

