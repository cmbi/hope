from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.sections import ImagesSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_has_active_site():
    """
    Tests that the active site section is correct when the mutation is in an
    active site.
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

    import pprint
    #pprint.pprint(output)

    eq_(output['type'], 'section')
    eq_(output['title'], 'Images')
    eq_(len(output['elements']), 5)

    p = output['elements'][0]
    eq_(p['elements'][0]['uri'], images['overview.png'])
    p = output['elements'][1]
    eq_(p['elements'][0]['uri'], images['grey.png'])
    p = output['elements'][2]
    eq_(p['elements'][0]['uri'], images['zoom.png'])
    p = output['elements'][3]
    eq_(p['elements'][0]['uri'], images['zoom2.png'])
    p = output['elements'][4]
    eq_(p['elements'][0]['uri'], images['zoom3.png'])
