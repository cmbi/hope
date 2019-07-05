from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.factories import AminoAcidSectionFactory
from hope.report.renderers import TestRenderer


def test_make_section_mutant_bigger():
    """
    Tests that the amino acids section is correct when the mutant is bigger
    than the wild type (Alanine mutates into Arginine).
    """
    job = Job('fake-report-id', 'ABCDEFG', 1, 'R')

    factory = AminoAcidSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Amino Acids')
    eq_(len(output['elements']), 5)

    p = output['elements'][0]
    ok_('mutation of a Alanine into a Arginine at position 1' in p['elements'][0]['text'])
    p = output['elements'][1]
    ok_('The figure below shows' in p['elements'][0]['text'])
    p = output['elements'][2]
    eq_(p['elements'][0]['uri'], 'images/aa/ala.jpg')
    eq_(p['elements'][2]['uri'], 'images/aa/arg.jpg')
    p = output['elements'][3]
    ok_('Each amino acid has its own specific' in p['elements'][0]['text'])
    ok_('The mutant residue is bigger' in p['elements'][1]['text'])
    ok_('The wild-type residue charge was NEUTRAL, the mutant residue charge is POSITIVE.' in p['elements'][2]['text'])
    ok_('The wild-type residue is more hydrophobic than the mutant residue.' in p['elements'][3]['text'])
    p = output['elements'][4]
    ok_('The report will evaluate the effect of the mutation' in p['elements'][0]['text'])


def test_make_section_non_standard_mutant():
    """
    Tests that the amino acids section is correct when a non-standard mutant is
    used.
    """
    job = Job('fake-report-id', 'ABCDEFG', 1, 'U')

    factory = AminoAcidSectionFactory(job)
    section = factory.make_section()
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(output['title'], 'Amino Acids')
    eq_(len(output['elements']), 5)

    p = output['elements'][3]
    ok_('you are mutating the wild-type residue into a residue-type that is considered non-natural.' in p['elements'][2]['text'])
