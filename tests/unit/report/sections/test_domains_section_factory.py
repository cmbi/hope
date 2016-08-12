# TODO: Check imports on all tests
from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.elements import Section
from hope.report.sections import DomainsSectionFactory
from hope.report.renderers import TestRenderer


def test_process_interpro_empty():
    """
    Tests that the section is empty when there are no interpro features.
    """
    job = Job('ABCDEFG', 5, 'P')

    factory = DomainsSectionFactory(job)
    section = Section('Domains')
    section = factory._process_interpro(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 0)


def test_process_interpro_multiple_all_domains():
    """
    Tests that the section is empty when there are multiple interpro features
    covering all special domains.
    """
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = RangeFeature('INTERPRO', 'uniprot', 4, 7)
    p1.metadata['ac_code'] = 'A12345'
    p1.metadata['note'] = 'SH2 motif'
    p1.metadata['go_terms'] = []
    p2 = RangeFeature('INTERPRO', 'uniprot', 4, 7)
    p2.metadata['ac_code'] = 'Z54321'
    p2.metadata['note'] = 'ABC Cadherin'
    p2.metadata['go_terms'] = []
    p3 = RangeFeature('INTERPRO', 'uniprot', 4, 7)
    p3.metadata['ac_code'] = 'G12321'
    p3.metadata['note'] = 'DEF Immunoglobulin'
    p3.metadata['go_terms'] = []
    user_sequence.add_feature(p1)
    user_sequence.add_feature(p2)
    user_sequence.add_feature(p3)

    factory = DomainsSectionFactory(job)
    section = Section('Domains')
    section = factory._process_interpro(section)
    output = section.render(TestRenderer())

    import pprint
    pprint.pprint(output)

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 0)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'nuc_int_neighbour'))


# def test_process_interpro_multiple_no_duplicates():
    # """
    # Tests that the section is empty when there are multiple interpro with
    # duplicates.
    # """
    # pass
