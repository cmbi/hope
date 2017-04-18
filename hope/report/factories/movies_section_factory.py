import os
from hope.report.elements import *
from flask import current_app


class MoviesSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Movies")

        movies = self._job.get_movies()

        if movies:
            section.add(LoadingImage(movies['turning.gif'], 'report.yasara_file'))
            p1 = Paragraph()
            p1.add(Text('movies', 'turning'))
            section.add(p1)

            section.add(LoadingImage(movies['morphing.gif'], 'report.yasara_file'))
            p2 = Paragraph()
            p2.add(Text('movies', 'morphing'))
            section.add(p2)

        return section
