from nose.tools import eq_, ok_

from hope.models import Job, RangeFeature
from hope.report.elements import Section
from hope.report.factories import StructureSectionFactory
from hope.report.renderers import TestRenderer


def test_process_active_site():
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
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
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    f1 = RangeFeature('TRANSMEM', 'uniprot', 2, 7)
    user_sequence.add_feature(f1)

    factory = StructureSectionFactory(job)
    section = Section('Structure')
    section = factory._process_transmembrane_domains(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Structure')
    eq_(len(output['elements']), 5)


def test_process_repeats():
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    f1 = RangeFeature('REPEAT', 'uniprot', 2, 7)
    f1.metadata['note'] = 'Test Name'
    user_sequence.add_feature(f1)

    factory = StructureSectionFactory(job)
    section = Section('Structure')
    section = factory._process_repeats(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Structure')
    eq_(len(output['elements']), 1)
    ok_('this repeat is named Test Name' in output['elements'][0]['text'])


def test_helix_proline_mutation():
    job = Job('fake-report-id', 
              'GLFTAINLGLKKEPNVARVGSVAIKLCNLLKIAPPAV' +
              'CQSIVHLFEDDMVEVWRRSVLSPSEACGLLLGSTCGH' +
              'WDIFSSWNIS', 44, 'P')
    user_sequence = job.get_sequence('user')
    f = RangeFeature('HELIX', 'whatif', 16, 61)
    user_sequence.add_feature(f)

    section = Section("Structure")
    factory = StructureSectionFactory(job)
    section = factory._process_proline_effect(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Structure')
    eq_(len(output['elements']), 3)
    ok_('proline disrupts' in output['elements'][2]['text'].lower())
    ok_('helix' in output['elements'][2]['text'].lower())
