from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.elements import Section
from hope.report.sections import StructureSectionFactory
from hope.report.renderers import TestRenderer


def test_process_active_site():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    user_sequence.add_feature(RangeFeature('ACT_SITE', 'uniprot', 2, 4))

    factory = StructureSectionFactory(job)
    section = Section('Structure')
    section = factory._process_active_site(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Structure')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    ok_('is located very close to the active site' in p['elements'][0]['text'])


def test_process_transmembrane_domains():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    f1 = RangeFeature('TRANSMEM', 'uniprot', 2, 7)
    user_sequence.add_feature(f1)

    factory = StructureSectionFactory(job)
    section = Section('Structure')
    section = factory._process_transmembrane_domains(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Structure')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
