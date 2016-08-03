from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.sections import StructureSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_next_to_active_site():
    """
    Tests that the active site section is correct when the mutated residue is
    next to an active site.
    """
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    user_sequence.add_feature(RangeFeature('ACT_SITE', 'uniprot', 2, 4))

    factory = StructureSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Structure')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    ok_('is located very close to the active site' in p['elements'][0]['text'])
