import os

from nose.tools import eq_, ok_, with_setup, timed

from hope.services.uniprot import humsavar, uniprot


def setup():
    from hope.settings import HUMSAVAR_URL, UNIPROT_URL
    humsavar.url = HUMSAVAR_URL
    humsavar.output_dir = '/tmp'
    uniprot.url = UNIPROT_URL


def teardown():
    pass


@with_setup(setup, teardown)
def test_uniprot_get_dataset_entry():
    entry = uniprot.get_dataset_entry('uniprot', 'CRAM_CRAAB')


@with_setup(setup, teardown)
def test_humsavar_get_entry():
    entry = humsavar.get_entry('VAR_014910')
    eq_(entry['main_gene_name'], 'POLG')
    eq_(entry['swiss_prot_ac'], 'P54098')
    eq_(entry['aa_change'], 'Arg1146Cys')
    eq_(entry['type_of_variant'], 'Disease')
    eq_(entry['db_snp'], 'rs2307440')
    eq_(entry['disease_name'], 'Progressive external ophthalmoplegia with mitochondrial DNA deletions, autosomal recessive, 1 (PEOB1) [MIM:258450]')


@with_setup(setup, teardown)
def test_is_obsolete():
    eq_(True, uniprot.is_obsolete('A0A1A5S9D3'))
    eq_(False, uniprot.is_obsolete('P54098'))
