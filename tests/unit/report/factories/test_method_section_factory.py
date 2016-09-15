from mock import MagicMock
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

    job = Job('ABCDEFG', 5, 'P')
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
    pdb_blast_hit = BlastHit('pdb', '1crn')
    pdb_blast_hit.set_hit_type(BlastHit.HitType.template)
    pdb_blast_hit.get_identity = MagicMock(return_value=100)
    pdb_blast_hit.get_required_identity = MagicMock(return_value=100)

    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('ABCDEFG', 5, 'P')
    job.set_blast_hit('pdb', pdb_blast_hit)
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
    pdb_blast_hit = BlastHit('pdb', '1crn')
    pdb_blast_hit.set_hit_type(BlastHit.HitType.template)
    pdb_blast_hit.get_identity = MagicMock(return_value=47)
    pdb_blast_hit.get_required_identity = MagicMock(return_value=50)

    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('ABCDEFG', 5, 'P')
    job.set_blast_hit('pdb', pdb_blast_hit)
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
    pdb_blast_hit = BlastHit('pdb', '1crn')
    pdb_blast_hit.set_hit_type(BlastHit.HitType.structure)

    su_blast_hit = BlastHit('swissprot', 'Q59080_9BACL')

    job = Job('ABCDEFG', 5, 'P')
    job.set_blast_hit('pdb', pdb_blast_hit)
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


@raises(ValueError)
def test_make_section_invalid_blast_hit_type():
    """
    Tests that an ValueError is raised when the blast hit is neither a template
    nor a structure.
    """

    pdb_blast_hit = BlastHit('pdb', '1crn')
    pdb_blast_hit.set_hit_type(None)

    job = Job('ABCDEFG', 5, 'P')
    job.set_blast_hit('pdb', pdb_blast_hit)

    factory = MethodSectionFactory(job)
    section = factory.make_section()
