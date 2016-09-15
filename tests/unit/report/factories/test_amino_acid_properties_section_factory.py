import codecs
from ConfigParser import SafeConfigParser

from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, Job, RangeFeature
from hope.report.elements import Section
from hope.report.factories import AminoAcidPropertiesSectionFactory
from hope.report.renderers import TestRenderer

from mock import MagicMock
from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, ContactFeature, Job, PointFeature
from hope.report.elements import Section
from hope.report.factories import ContactsSectionFactory
from hope.report.renderers import TestRenderer


# TODO: Hardcoded path
# TODO: Wrap it?
ini = SafeConfigParser()
path = '/home/jon/projects/jonblack/hope-flask/hope/report/content_text.ini'
ini.readfp(codecs.open(path, 'r', 'utf8'))


def test_process_solvent_access_no_difference():
    """
    Tests that the images section is correct when there is no difference
    between the widltype and mutant residue properties.
    """
    job = Job('ABCDIFG', 5, 'L')

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'no_difference'))


def test_process_solvent_access_all_different_is_buried():
    """
    Tests that the section is correct when all amino acid properties are
    different and the residue is buried.
    """
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SOLVENT_ACCESS', 'reprof', 5, 6)
    p1.metadata['score'] = 45
    user_sequence.add_feature(p1)

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 3)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'charge_difference'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'charge_buried_mut_neutral'))
    p = output['elements'][1]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'size_differs'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'size_mut_smaller'))
    eq_(p['elements'][2]['text'], ini.get('aa_prop', 'size_mut_smaller_buried'))
    p = output['elements'][2]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'hydrophobicity_differs'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'hydro_buried_mut_more_hydrophobic'))
    eq_(p['elements'][2]['text'], ini.get('aa_prop', 'reprof'))


def test_process_solvent_access_all_different_is_buried_wildtype_neutral():
    """
    Tests that the section is correct when all amino acid properties are
    different, the residue is buried and the wildtype charge is neutral.
    """
    job = Job('ABCDAFG', 5, 'E')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SOLVENT_ACCESS', 'reprof', 5, 6)
    p1.metadata['score'] = 45
    user_sequence.add_feature(p1)

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 3)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'charge_difference'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'charge_buried_wld_neutral'))


def test_process_solvent_access_all_different_is_buried_wildtype_other_charge():
    job = Job('ABCDEFG', 5, 'R')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SOLVENT_ACCESS', 'reprof', 5, 6)
    p1.metadata['score'] = 45
    user_sequence.add_feature(p1)

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 2)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'charge_difference'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'charge_buried_other'))


def test_process_solvent_access_all_different_not_buried():
    job = Job('ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SOLVENT_ACCESS', 'reprof', 5, 6)
    p1.metadata['score'] = 55
    user_sequence.add_feature(p1)

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 3)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'charge_difference'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'charge_notburied_mut_neutral'))
    p = output['elements'][1]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'size_differs'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'size_mut_smaller'))
    eq_(p['elements'][2]['text'], ini.get('aa_prop', 'size_mut_smaller_notburied'))
    p = output['elements'][2]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'hydrophobicity_differs'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'reprof'))


def test_process_solvent_access_all_different_not_buried_wiltype_neutral():
    job = Job('ABCDAFG', 5, 'E')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SOLVENT_ACCESS', 'reprof', 5, 6)
    p1.metadata['score'] = 55
    user_sequence.add_feature(p1)

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 3)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'charge_difference'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'charge_notburied_wld_neutral'))


def test_process_solvent_access_all_different_not_buried_other_charge():
    job = Job('ABCDEFG', 5, 'R')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SOLVENT_ACCESS', 'reprof', 5, 6)
    p1.metadata['score'] = 55
    user_sequence.add_feature(p1)

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 2)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'charge_difference'))
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'charge_notburied_other'))


def test_process_no_solvent_mutant_neutral():
    job = Job('ABCDEFG', 5, 'P')

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 3)

    p = output['elements'][0]
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'no_solvent_charge_mut_neutral'))


def test_process_no_solvent_wildtype_neutral():
    job = Job('ABCDAFG', 5, 'E')

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 3)

    p = output['elements'][0]
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'no_solvent_charge_wld_neutral'))


def test_process_no_solvent_other_charge():
    job = Job('ABCDEFG', 5, 'R')

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_solvent_access(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 2)

    p = output['elements'][0]
    eq_(p['elements'][1]['text'], ini.get('aa_prop', 'no_solvent_charge_other'))


def test_process_torsion_angles_only_glycine():
    job = Job('ABCDEFG', 7, 'P')

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_torsion_angles(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'torsion_glycine'))


def test_process_torsion_angles_only_proline():
    job = Job('ABCDEFP', 7, 'G')

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_torsion_angles(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'torsion_proline'))


def test_process_torsion_angles_regular_helix_wildtype_gylcine():
    job = Job('ABCDEFG', 7, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('PHI', 'whatif', 7)
    p1.metadata['score'] = 0
    user_sequence.add_feature(p1)
    p2 = PointFeature('PSI', 'whatif', 7)
    p2.metadata['score'] = 0
    user_sequence.add_feature(p2)

    factory = AminoAcidPropertiesSectionFactory(job)
    section = Section("Amino Acid Properties")
    section = factory._process_torsion_angles(section)
    output = section.render(TestRenderer())

    eq_(output['type'], 'section')
    eq_(len(output['elements']), 1)

    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('aa_prop', 'torsion_glycine'))
