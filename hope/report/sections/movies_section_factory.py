from hope.report.elements import *

class MoviesSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Movies")

        movies = self._job.get_movies()

        if movies:
            p1 = Paragraph()
            p1.add(Image(movies['turning.gif']))
            p1.add(Text('movies', 'turning'))
            p2 = Paragraph()
            p2.add(Image(movies['morphing.gif']))
            p2.add(Text('movies', 'morphing'))
            section.add(p1)
            section.add(p2)

        return section
