from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.factories import VariantsSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_sequence_variant_matches_mutant():
    """
    Tests that the variants section is correct when there is a sequence
    variants that matches the mutant.
    """
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    variant = RangeFeature('SEQUENCE_VARIANT', 'uniprot', 4, 6)
    variant.metadata['variation'] = 'P'
    variant.metadata['feature_id'] = 'ID123456'
    variant.metadata['note'] = 'variant note'
    user_sequence.add_feature(variant)

    factory = VariantsSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Variants')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    t = p['elements'][0]['text']
    ok_('Your mutation matches a previously described variant' in t)
    l = p['elements'][2]
    eq_(l['url'], 'http://www.expasy.org/cgi-bin/variant_pages/get-sprot-variant.pl?ID123456')
    eq_(l['text'], 'ID123456')
    t = p['elements'][3]['text']
    ok_('is annotated as: variant note' in t)
    t = p['elements'][4]['text']
    ok_('spans multiple residues' in t)
