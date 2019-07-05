from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.factories import ImagesSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_has_images():
    """
    Tests that the images section is correct when there are images to display.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    images = {
        'overview.png': 'path/to/overview.png',
        'grey.png': 'path/to/grey.png',
        'zoom.png': 'path/to/zoom.png',
        'zoom2.png': 'path/to/zoom2.png',
        'zoom3.png': 'path/to/zoom3.png',
    }
    job.set_images(images)
    movies = {
        'turning.gif': 'path/to/turning.gif',
        'morphing.gif': 'path/to/morphing.gif'
    }
    job.set_movies(movies)

    factory = ImagesSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Images')
    eq_(len(output['elements']), 1)
    carousel = output['elements'][0]
    eq_(len(carousel['slides']), 7)
    slides = carousel['slides']

    img = slides[0]['elements'][0]
    eq_(img['uri'], images['overview.png'])
    img = slides[1]['elements'][0]
    eq_(img['uri'], images['grey.png'])
    img = slides[2]['elements'][0]
    eq_(img['uri'], images['zoom.png'])
    img = slides[3]['elements'][0]
    eq_(img['uri'], images['zoom2.png'])
    img = slides[4]['elements'][0]
    eq_(img['uri'], images['zoom3.png'])
    img = slides[5]['elements'][0]
    eq_(img['uri'], movies['turning.gif'])
    img = slides[6]['elements'][0]
    eq_(img['uri'], movies['morphing.gif'])
