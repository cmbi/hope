import os

from nose.tools import eq_, ok_, with_setup, timed

from hope.services.uniprot import humsavar, uniprot


def setup():
    from hope.default_settings import HUMSAVAR_URL, UNIPROT_URL
    humsavar.url = HUMSAVAR_URL
    humsavar.output_dir = '/tmp'
    uniprot.url = UNIPROT_URL


def teardown():
    pass


@with_setup(setup, teardown)
def test_uniprot_get_dataset_entry():
    entry = uniprot.get_dataset_entry('uniprot', 'CRAM_CRAAB')


@with_setup(setup, teardown)
@timed(1)
def test_humsavar_get_entry_timed():
    entries = {
        'VAR_045811', 'VAR_045533', 'VAR_045118', 'VAR_045030', 'VAR_045432',
        'VAR_045101', 'VAR_045534', 'VAR_005959', 'VAR_045031', 'VAR_045433',
        'VAR_045102', 'VAR_045535', 'VAR_045119', 'VAR_045032', 'VAR_045434',
        'VAR_045103', 'VAR_045536', 'VAR_045120', 'VAR_045033', 'VAR_045435',
    }
    for entry in entries:
        assert(humsavar.get_entry(entry) is not None)


@with_setup(setup, teardown)
def test_humsavar_get_entry():
    entry = humsavar.get_entry('VAR_014910')
    eq_(entry['main_gene_name'], 'POLG')
    eq_(entry['swiss_prot_ac'], 'P54098')
    eq_(entry['aa_change'], 'Arg1146Cys')
    eq_(entry['type_of_variant'], 'Disease')
    eq_(entry['db_snp'], 'rs2307440')
    eq_(entry['disease_name'], 'Progressive external ophthalmoplegia with mitochondrial DNA deletions, autosomal recessive, 1 (PEOB1) [MIM:258450]')
