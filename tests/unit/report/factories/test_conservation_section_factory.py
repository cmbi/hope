import codecs
from ConfigParser import SafeConfigParser

from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, PointFeature
from hope.report.factories import ConservationSectionFactory
from hope.report.renderers import TestRenderer


# TODO: Hardcoded path
# TODO: Wrap it?
ini = SafeConfigParser()
path = '/home/jon/projects/jonblack/hope-flask/hope/report/content_text.ini'
ini.readfp(codecs.open(path, 'r', 'utf8'))


def test_make_section_conserved():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 100
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'conserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'conserved_mutantdifferent'))


def test_make_section_very_conserved_mutant_occurs():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 76
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)
    p2 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p2.metadata['score'] = 10
    p2.metadata['mutant'] = 'P'
    user_sequence.add_feature(p2)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'veryconserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'veryconserved_mutantoccurs'))


def test_make_section_very_conserved_similar_mutant():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 76
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)
    p2 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p2.metadata['score'] = 0
    p2.metadata['mutant'] = 'P'
    user_sequence.add_feature(p2)
    p3 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p3.metadata['score'] = 0
    p3.metadata['mutant'] = 'K'
    user_sequence.add_feature(p3)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'veryconserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'veryconserved_similarmutantoccurs'))


def test_make_section_not_conserved():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 49
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)
    p2 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p2.metadata['score'] = 51
    p2.metadata['mutant'] = 'P'
    user_sequence.add_feature(p2)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'notconserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'notconserved_mutantcommon'))


def test_make_section_not_conserved_similar_mutant():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 49
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)
    p2 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p2.metadata['score'] = 49
    p2.metadata['mutant'] = 'P'
    user_sequence.add_feature(p2)
    p3 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p3.metadata['score'] = 60
    p3.metadata['mutant'] = 'L'
    user_sequence.add_feature(p3)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'notconserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'notconserved_othermutantcommon'))


def test_make_section_not_conserved_mutant_never():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 49
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)
    p2 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p2.metadata['score'] = 25
    p2.metadata['mutant'] = 'L'
    user_sequence.add_feature(p2)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'notconserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'notconserved_mutantoccursnever'))


def test_make_section_not_conserved_other_mutant_common():
    job = Job('ABCDEFG', 5, 'R')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 49
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)
    p2 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p2.metadata['score'] = 51
    p2.metadata['mutant'] = 'H'
    user_sequence.add_feature(p2)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'notconserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'notconserved_othermutantcommon'))
    eq_(p['elements'][2]['text'], ini.get('conservation', 'notconserved_differentmutantcommon'))


def test_make_section_near_conserved_position():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 4)
    p1.metadata['score'] = 91
    p1.metadata['mutant'] = 'D'
    user_sequence.add_feature(p1)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'conservedneighbour'))


def test_make_section_medium_conserved_mutant_occurs():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 55
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)
    p2 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p2.metadata['score'] = 49
    p2.metadata['mutant'] = 'P'
    user_sequence.add_feature(p2)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'mediumconserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'mediumconserved_mutantoccurs'))


def test_make_section_medium_conserved_similar_mutant():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p1.metadata['score'] = 55
    p1.metadata['mutant'] = 'E'
    user_sequence.add_feature(p1)
    p2 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p2.metadata['score'] = 0
    p2.metadata['mutant'] = 'P'
    user_sequence.add_feature(p2)
    p3 = PointFeature('PROFILE_HSSP', 'hssp', 5)
    p3.metadata['score'] = 49
    p3.metadata['mutant'] = 'K'
    user_sequence.add_feature(p3)

    factory = ConservationSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Conservation')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('conservation', 'mediumconserved'))
    eq_(p['elements'][1]['text'], ini.get('conservation', 'mediumconserved_similarmutant'))
