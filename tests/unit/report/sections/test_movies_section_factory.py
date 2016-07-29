from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.sections import MoviesSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_has_movies():
    """
    Tests that the movies section is correct when there are movies to display.
    """
    job = Job('ABCDEFG', 5, 'P')
    movies = {
        'turning.gif': 'path/to/turning.gif',
        'morphing.gif': 'path/to/morphing.gif',
    }
    job.set_movies(movies)

    factory = MoviesSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Movies')
    eq_(len(output['elements']), 2)

    p = output['elements'][0]
    eq_(p['elements'][0]['uri'], movies['turning.gif'])
    p = output['elements'][1]
    eq_(p['elements'][0]['uri'], movies['morphing.gif'])
