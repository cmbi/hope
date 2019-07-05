from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, PointFeature
from hope.report.factories import MotifsSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section():
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('SLIM', 'kmad', 5)
    p1.metadata['name'] = 'N-glycosylation'
    p1.metadata['class'] = 'class1'
    p1.metadata['mutant_status'] = '0'
    p1.metadata['wild_status'] = '4'
    p1.metadata['description'] = 'p1'
    user_sequence.add_feature(p1)
    p2 = PointFeature('SLIM', 'kmad', 5)
    p2.metadata['name'] = 'phosphorylation'
    p2.metadata['class'] = 'class2'
    p2.metadata['mutant_status'] = '1'
    p2.metadata['wild_status'] = '0'
    p2.metadata['description'] = 'p2'
    user_sequence.add_feature(p2)
    p3 = PointFeature('SLIM', 'kmad', 5)
    p3.metadata['name'] = 'other'
    p3.metadata['class'] = 'class3'
    p3.metadata['mutant_status'] = '4'
    p3.metadata['wild_status'] = '0'
    p3.metadata['description'] = 'p3'
    user_sequence.add_feature(p3)
    p4 = PointFeature('SLIM', 'kmad', 5)
    p4.metadata['name'] = 'other'
    p4.metadata['class'] = 'class4'
    p4.metadata['mutant_status'] = '0'
    p4.metadata['wild_status'] = '1'
    p4.metadata['description'] = 'p4'
    user_sequence.add_feature(p4)

    factory = MotifsSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Motifs')
    eq_(len(output['elements']), 6)
