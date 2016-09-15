# TODO: Check imports on all tests
import codecs
from ConfigParser import SafeConfigParser

from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import (BlastHit, Job, ContactFeature, PointFeature,
                         RangeFeature)
from hope.report.elements import Section
from hope.report.factories import DomainsSectionFactory
from hope.report.renderers import TestRenderer


# TODO: Hardcoded path
# TODO: Wrap it?
ini = SafeConfigParser()
path = '/home/jon/projects/jonblack/hope-flask/hope/report/content_text.ini'
ini.readfp(codecs.open(path, 'r', 'utf8'))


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
    Tests that the section is correct when there are multiple interpro features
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

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 3)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('domains', 'hasdomain'))
    eq_(p['elements'][1]['text'], 'Sh2 Motif')
    eq_(p['elements'][2]['text'], 'A12345')
    eq_(p['elements'][2]['url'], 'http://www.ebi.ac.uk/interpro/entry/A12345')
    eq_(p['elements'][3]['text'], ini.get('domains', 'sh2'))
    p = output['elements'][1]
    eq_(p['elements'][0]['text'], ini.get('domains', 'hasdomain'))
    eq_(p['elements'][1]['text'], 'Abc Cadherin')
    eq_(p['elements'][2]['text'], 'Z54321')
    eq_(p['elements'][2]['url'], 'http://www.ebi.ac.uk/interpro/entry/Z54321')
    eq_(p['elements'][3]['text'], ini.get('domains', 'cadherin'))
    p = output['elements'][2]
    eq_(p['elements'][0]['text'], ini.get('domains', 'hasdomain'))
    eq_(p['elements'][1]['text'], 'Def Immunoglobulin')
    eq_(p['elements'][2]['text'], 'G12321')
    eq_(p['elements'][2]['url'], 'http://www.ebi.ac.uk/interpro/entry/G12321')
    eq_(p['elements'][3]['text'], ini.get('domains', 'immunoglobulin'))


def test_process_interpro_go_terms():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = RangeFeature('INTERPRO', 'uniprot', 4, 7)
    p1.metadata['note'] = 'empty'
    p1.metadata['ac_code'] = 'A12345'
    p1.metadata['go_terms'] = [
        {
            'name': 'gt1',
            'id': 'gt1',
            'interesting_parents': [
                { 'name': 'ip1', 'id': 'ip1' },
                { 'name': 'ip2', 'id': 'ip2' },
                { 'name': 'ip3', 'id': 'ip3' },
            ]
        },
    ]
    user_sequence.add_feature(p1)

    factory = DomainsSectionFactory(job)
    section = Section('Domains')
    section = factory._process_interpro(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 5)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('domains', 'hasdomain'))
    eq_(p['elements'][1]['text'], 'Empty')
    eq_(p['elements'][2]['text'], 'A12345')
    eq_(p['elements'][2]['url'], 'http://www.ebi.ac.uk/interpro/entry/A12345')
    p = output['elements'][1]
    eq_(p['elements'][0]['text'], ini.get('domains', 'go_intro'))
    p = output['elements'][2]
    eq_(p['elements'][0]['type'], 'list')
    l = p['elements'][0]
    eq_(l['elements'][0]['elements'][0]['text'], 'Gt1')
    eq_(l['elements'][0]['elements'][1]['text'], 'gt1')
    eq_(l['elements'][0]['elements'][1]['url'], 'http://www.ebi.ac.uk/interpro/entry/gt1')


def test_process_spatial_no_touched_domains_not_buried_solvents():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SPATIAL', 'uniprot', 5, 7)
    user_sequence.add_feature(p1)
    p2 = PointFeature('SOLVENT_ACCESS', 'uniprot', 5)
    user_sequence.add_feature(p2)

    factory = DomainsSectionFactory(job)
    section = Section('Domains')
    section = factory._process_spatial(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('domains', 'notburied_unknown'))


def test_process_spatial_touched_domains():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SPATIAL', 'uniprot', 5, 7)
    user_sequence.add_feature(p1)
    p2 = RangeFeature('INTERPRO', 'uniprot', 4, 7)
    p2.metadata['note'] = 'empty'
    p2.metadata['ac_code'] = 'A12345'
    p2.metadata['go_terms'] = [
        {
            'name': 'binding',
            'id': 'gt1',
            'interesting_parents': [
                { 'name': 'ip1', 'id': 'ip1' },
                { 'name': 'ip2', 'id': 'ip2' },
                { 'name': 'ip3', 'id': 'ip3' },
            ]
        },
        {
            'name': 'inhibitor',
            'id': 'gt1',
            'interesting_parents': [
                { 'name': 'ip1', 'id': 'ip1' },
                { 'name': 'ip2', 'id': 'ip2' },
                { 'name': 'ip3', 'id': 'ip3' },
            ]
        },
        {
            'name': 'regulator',
            'id': 'gt1',
            'interesting_parents': [
                { 'name': 'ip1', 'id': 'ip1' },
                { 'name': 'ip2', 'id': 'ip2' },
                { 'name': 'ip3', 'id': 'ip3' },
            ]
        },
        {
            'name': 'activity',
            'id': 'gt1',
            'interesting_parents': [
                { 'name': 'ip1', 'id': 'ip1' },
                { 'name': 'ip2', 'id': 'ip2' },
                { 'name': 'ip3', 'id': 'ip3' },
            ]
        },
    ]
    user_sequence.add_feature(p2)

    factory = DomainsSectionFactory(job)
    section = Section('Domains')
    section = factory._process_spatial(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 5)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('domains', 'activity_regulator'))
    p = output['elements'][1]
    eq_(p['elements'][0]['text'], ini.get('domains', 'activity_other'))
    p = output['elements'][2]
    eq_(p['elements'][0]['text'], ini.get('domains', 'activity_inhibitor'))
    p = output['elements'][3]
    eq_(p['elements'][0]['text'], ini.get('domains', 'activity_binding'))
    p = output['elements'][4]
    eq_(p['elements'][0]['text'], ini.get('domains', 'activity_activity'))
