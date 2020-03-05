import os

from nose.tools import eq_, ok_, with_setup, timed

from hope.services.mrs import mrs_search
from hope.services.uniprot import humsavar, uniprot
from hope.services.helpers.cache import cache_manager

from hope import settings


def setup():
    humsavar.url = settings.HUMSAVAR_URL
    humsavar.output_dir = '/tmp'
    mrs_search.wsdl_url = settings.MRS_SEARCH_WSDL_URL
    mrs_search.endpoint_url = settings.MRS_SEARCH_ENDPOINT_URL
    cache_manager.disable()


def teardown():
    pass


@with_setup(setup, teardown)
def test_uniprot_get_dataset_entry():
    entry = uniprot.get_dataset_entry('uniprot', 'CRAM_CRAAB')
    entry = uniprot.get_dataset_entry('uniprot', 'ADRB2_HUMAN')
    entry = uniprot.get_dataset_entry('uniprot', 'P07550')
    entry = uniprot.get_dataset_entry('uniprot', 'A0A0A8DYF1_9XANT')


@with_setup(setup, teardown)
def test_humsavar_get_entry():
    entry = humsavar.get_entry('VAR_014910')
    eq_(entry['main_gene_name'], 'POLG')
    eq_(entry['swiss_prot_ac'], 'P54098')
    eq_(entry['aa_change'], 'Arg1146Cys')
    eq_(entry['type_of_variant'], 'Disease')
    eq_(entry['db_snp'], 'rs2307440')
    eq_(entry['disease_name'], 'Progressive external ophthalmoplegia with mitochondrial DNA deletions, autosomal recessive, 1 (PEOB1) [MIM:258450]')
    eq_(False, uniprot.is_obsolete('P54098'))
