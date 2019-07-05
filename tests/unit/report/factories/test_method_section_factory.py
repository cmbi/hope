from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job
from hope.report.factories import MethodSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_no_structure():
    """
    Tests that the method section is correct when no structural information is
    available.
    """
    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    job.set_blast_hit('swissprot', su_blast_hit)

    factory = MethodSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Method')
    eq_(len(output['elements']), 1)
    eq_(output['elements'][0]['type'], 'paragraph')
    p = output['elements'][0]
    ok_('no structural information' in p['elements'][0]['text'])


def test_make_section_model_failed():
    """
    Tests that the method section is correct when a template was found but
    hommod failed to create a model
    """
    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    job.set_structure(None)
    job.set_model({
        "file_path": None,
        "template": {
            "ac_code": "1crn",
            "identity": 47,
            "required_identity": 50
            }
    })
    job.set_blast_hit('swissprot', su_blast_hit)

    factory = MethodSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Method')
    eq_(len(output['elements']), 1)
    eq_(output['elements'][0]['type'], 'paragraph')
    p = output['elements'][0]
    ok_('no structural information' in p['elements'][0]['text'])


def test_make_section_model():
    """
    Tests that the method section is correct when a template is used to build
    a model.
    """
    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    job.set_structure(None)
    job.set_model({
        "file_path": "/var/local/hope/hommod/1234-5678-9012.pdb",
        "template": {
            "ac_code": "1crn",
            "identity": 100,
            "required_identity": 100
            }
    })
    job.set_blast_hit('swissprot', su_blast_hit)

    factory = MethodSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    eq_(output['elements'][0]['type'], 'paragraph')
    p = output['elements'][0]
    eq_(len(p['elements']), 6)
    ok_('HOPE is able to build a model' in p['elements'][0]['text'])
    ok_('1crn' in p['elements'][2]['text'])
    ok_('structureId=1crn' in p['elements'][2]['url'])
    ok_('Q59080_9BACL' in p['elements'][4]['text'])
    ok_('Q59080_9BACL' in p['elements'][4]['url'])


def test_make_section_model_low_identity():
    """
    Tests that the method section is correct when a template is used to build
    a model and the template has low identity.
    """
    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    job.set_structure(None)
    job.set_model({
        "file_path": "/var/local/hope/hommod/1234-5678-9012.pdb",
        "template": {
            "ac_code": "1crn",
            "identity": 47,
            "required_identity": 50
            }
    })
    job.set_blast_hit('swissprot', su_blast_hit)

    factory = MethodSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    eq_(output['elements'][0]['type'], 'paragraph')
    p = output['elements'][0]
    eq_(len(p['elements']), 7)
    ok_('HOPE is able to build a model' in p['elements'][0]['text'])
    ok_('is very low' in p['elements'][1]['text'])


def test_make_section_structure():
    """
    Tests that the method section is correct when a structure has been found.
    """
    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    job.set_structure({ 'ac_code': '1crn' })
    job.set_model(None)
    job.set_blast_hit('swissprot', su_blast_hit)

    factory = MethodSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    eq_(output['elements'][0]['type'], 'paragraph')
    p = output['elements'][0]
    eq_(len(p['elements']), 6)
    ok_('structure of your protein of interest is known' in p['elements'][0]['text'])
    ok_('1crn' in p['elements'][2]['text'])
    ok_('structureId=1crn' in p['elements'][2]['url'])
    ok_('Q59080_9BACL' in p['elements'][4]['text'])
    ok_('Q59080_9BACL' in p['elements'][4]['url'])
