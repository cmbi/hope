from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.factories import CitationSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section():
    """
    Tests that the images section is correct when there are images to display.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')

    factory = CitationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Citation')
    eq_(len(output['elements']), 3)

    p = output['elements'][0]
    ok_('Please use the following citation' in p['elements'][0]['text'])
    p = output['elements'][1]
    ok_('Protein structure analysis of mutations' in p['elements'][0]['text'])
    p = output['elements'][2]
    eq_(p['elements'][1]['url'], 'http://dx.doi.org/10.1186/1471-2105-11-548')
    eq_(p['elements'][3]['url'], 'http://www.ncbi.nlm.nih.gov/pubmed/21059217')
