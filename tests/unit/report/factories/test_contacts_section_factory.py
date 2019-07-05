from unittest.mock import MagicMock

from nose.tools import eq_, ok_, raises

from hope.models import BlastHit, ContactFeature, Job, PointFeature
from hope.report.elements import Section
from hope.report.factories import ContactsSectionFactory
from hope.report.renderers import TestRenderer
from tests.unit.report.factories.helpers import ini


def test_process_metal_contacts_multiple():
    """
    Tests that the section contains the correct output when processing multiple
    metal contacts on the mutated residue.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('METAL', 'uniprot', 5)
    p1.metadata['note'] = 'Copper 3'
    p2 = PointFeature('METAL', 'uniprot', 5)
    p2.metadata['note'] = 'Magnesium'
    user_sequence.add_feature(p1)
    user_sequence.add_feature(p2)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_metal_contacts(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 2)
    p1 = output['elements'][0]
    eq_(len(p1['elements']), 6)
    p2 = output['elements'][1]
    eq_(len(p2['elements']), 6)

    ok_('Copper 3' in p1['elements'][2]['text'])
    ok_('Because the negative charge is lost' in p1['elements'][5]['text'])
    ok_('Magnesium' in p2['elements'][2]['text'])
    ok_('Because the negative charge is lost' in p2['elements'][5]['text'])


def test_process_metal_contacts_only_neighbour():
    """
    Tests that the section contains the correct output when processing a
    single neighbour contact.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = PointFeature('METAL', 'uniprot', 4)
    user_sequence.add_feature(p1)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_metal_contacts(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    p = output['elements'][0]
    ok_('affected by the mutation in its vicinity' in p['elements'][0]['text'])


def test_disulfide_bridges_one():
    """
    Tests that the section contains the correct output when processing a
    single disulfide bridge.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('DISULFID', 'uniprot', 5, 6)
    user_sequence.add_feature(p1)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_disulfide_bridges(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 2)
    p = output['elements'][0]
    ok_('residue is annotated in UniProt' in p['elements'][0]['text'])
    p = output['elements'][1]
    ok_('the differences between the old and new' in p['elements'][0]['text'])


def test_disulfide_bridges_neighbour_only():
    """
    Tests that the section contains the correct output when processing a
    single disulfide bridge on a neighbour.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('DISULFID', 'uniprot', 4, 6)
    user_sequence.add_feature(p1)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_disulfide_bridges(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    p = output['elements'][0]
    ok_('that makes a cysteine bond' in p['elements'][0]['text'])


def test_process_ligand_contacts_multiple():
    """
    Test that the section contains the correct output when processing
    multiple ligands.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('LIGAND', 'whatif', 5, 6)
    p1.metadata['note'] = 'TLA'
    user_sequence.add_feature(p1)
    p2 = ContactFeature('LIGAND', 'whatif', 5, 7)
    p2.metadata['note'] = 'MAN'
    user_sequence.add_feature(p2)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_ligand_contacts(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 3)
    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'ligand_whatif'))
    eq_(p['elements'][1]['text'], 'TLA')
    p = output['elements'][1]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'ligand_whatif'))
    eq_(p['elements'][1]['text'], 'MAN')
    p = output['elements'][2]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'ligand_aa_prop_differ'))


def test_process_ligand_contacts_neighbour_only():
    """
    Test that the section contains the correct output when processing
    multiple ligands.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('LIGAND', 'whatif', 4, 6)
    user_sequence.add_feature(p1)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_ligand_contacts(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'ligand_neighbour'))


def test_process_hydrogen_bonds_none():
    """
    Tests that the section is empty when there are no hydrogen bonds.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_hydrogen_bonds(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 0)


def test_process_hydrogen_bonds_multiple():
    """
    Tests that the section is correct when there are multiple hydrogen bonds.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    c1 = ContactFeature('HYDROGEN_BOND', 'whatif', 5, 6)
    c1.metadata['score'] = 3.5
    c1.metadata['note'] = ''
    user_sequence.add_feature(c1)
    c2 = ContactFeature('HYDROGEN_BOND', 'whatif', 5, 7)
    c2.metadata['score'] = 3.0
    c2.metadata['note'] = ''
    user_sequence.add_feature(c2)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_hydrogen_bonds(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 3)
    p = output['elements'][0]
    ok_('forms a hydrogen bond with' in p['elements'][0]['text'])
    l = p['elements'][1]
    eq_(len(l['elements']), 2)

    eq_('Phenylalanine at position 6', l['elements'][0]['text'])
    eq_('Glycine at position 7', l['elements'][1]['text'])


def test_process_dna_interactions_neighbour_only():
    """
    Test that the section contains the correct output when processing
    dna interactions on the neighbouring residues.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('DNA_BIND', 'whatif', 4, 6)
    user_sequence.add_feature(p1)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_dna_interactions(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'dna_int_neighbour'))


def test_process_bindings_sites_neighbour_only():
    """
    Test that the section contains the correct output when processing
    bindings sites on the neighbouring residues.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('BINDING', 'whatif', 4, 6)
    user_sequence.add_feature(p1)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_bindings_sites(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'bindingsite_neighbour'))


def test_process_salt_bridges_multiple():
    """
    Test that the section contains the correct output when processing
    multiple salt bridges.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('SALT_BRIDGE', 'whatif', 5, 6)
    user_sequence.add_feature(p1)
    p2 = ContactFeature('SALT_BRIDGE', 'whatif', 5, 7)
    user_sequence.add_feature(p2)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_salt_bridges(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 3)
    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'salt_bridge'))
    p = output['elements'][1]
    l = p['elements'][0]['elements']
    ok_('Phenylalanine at position 6' in l[0]['text'])
    ok_('Glycine at position 7' in l[1]['text'])
    p = output['elements'][2]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'salt_bridge_charge_differs'))


def test_process_nucleotide_interactions_mutant():
    """
    Test that the section contains the correct output when processing
    nucleotide interactions on the mutated residue.
    """

    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('NP_BIND', 'whatif', 5, 7)
    p1.metadata['note'] = '{}'
    user_sequence.add_feature(p1)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_nucleotide_interactions(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'nuc_int_aa_prop_differ'))


def test_process_nucleotide_interactions_neighbour_only():
    """
    Test that the section contains the correct output when processing
    nucleotide interactions on the neighbouring residues.
    """
    job = Job('fake-report-id', 'ABCDEFG', 5, 'P')
    user_sequence = job.get_sequence('user')
    p1 = ContactFeature('NP_BIND', 'whatif', 4, 6)
    user_sequence.add_feature(p1)

    factory = ContactsSectionFactory(job)
    section = Section("Contacts")
    section = factory._process_nucleotide_interactions(section)
    output = section.render(TestRenderer())

    eq_(len(output['elements']), 1)
    p = output['elements'][0]
    eq_(p['elements'][0]['text'], ini.get('contacts', 'nuc_int_neighbour'))
