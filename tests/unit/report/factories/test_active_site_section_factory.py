from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.factories import ActiveSiteSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_has_active_site():
    """
    Tests that the active site section is correct when the mutation is in an
    active site.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    user_sequence.add_feature(RangeFeature('ACT_SITE', 'uniprot', 4, 6))

    factory = ActiveSiteSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Active Site')
    eq_(len(output['elements']), 1)
    eq_(output['elements'][0]['type'], 'paragraph')
    p = output['elements'][0]
    ok_('This residue is located in the active site' in p['elements'][0]['text'])


def test_make_section_no_active_site():
    """
    Tests that the active site section is correct when the mutation is not in
    an active site.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    user_sequence.add_feature(RangeFeature('ACT_SITE', 'uniprot', 1, 3))

    factory = ActiveSiteSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Active Site')
    eq_(len(output['elements']), 0)
