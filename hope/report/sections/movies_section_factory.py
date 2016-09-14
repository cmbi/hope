from hope.report.elements import *

class MoviesSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Movies")

        movies = self._job.get_movies()

        if movies:
            section.add(Image(movies['turning.gif'], 'report.yasara_file'))
            p1 = Paragraph()
            p1.add(Text('movies', 'turning'))
            section.add(p1)

            section.add(Image(movies['morphing.gif'], 'report.yasara_file'))
            p2 = Paragraph()
            p2.add(Text('movies', 'morphing'))
            section.add(p2)

        return section
