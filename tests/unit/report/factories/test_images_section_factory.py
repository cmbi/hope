from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.factories import ImagesSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_has_images():
    """
    Tests that the images section is correct when there are images to display.
    """
    job = Job('ABCDEFG', 5, 'P')
    images = {
        'overview.png': 'path/to/overview.png',
        'grey.png': 'path/to/grey.png',
        'zoom.png': 'path/to/zoom.png',
        'zoom2.png': 'path/to/zoom2.png',
        'zoom3.png': 'path/to/zoom3.png'
    }
    job.set_images(images)

    factory = ImagesSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Images')
    eq_(len(output['elements']), 10)

    img = output['elements'][0]
    eq_(img['uri'], images['overview.png'])
    img = output['elements'][2]
    eq_(img['uri'], images['grey.png'])
    img = output['elements'][4]
    eq_(img['uri'], images['zoom.png'])
    img = output['elements'][6]
    eq_(img['uri'], images['zoom2.png'])
    img = output['elements'][8]
    eq_(img['uri'], images['zoom3.png'])
