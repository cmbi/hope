from mock import patch
from nose.tools import eq_

from hope.domain.features.providers.uniprot import UniprotFeatureProvider


@patch('hope.domain.features.providers.uniprot.get_humsavar')
def test_get_humsavar_entry(mock_get_humsavar):
    humsavar = 'CBL       P22681     VAR_071042  p.Tyr371His    Unclassified  rs267606706 -'
    mock_get_humsavar.return_value = humsavar

    provider = UniprotFeatureProvider()
    entry = provider._get_humsavar_entry('VAR_071042')

    eq_(entry['main_gene_name'], 'CBL')
    eq_(entry['swiss_prot_ac'], 'P22681')
    eq_(entry['ft_id'], 'VAR_071042')
    eq_(entry['aa_change'], 'Tyr371His')
    eq_(entry['type_of_variant'], 'Unclassified')
    eq_(entry['db_snp'], 'rs267606706')
    eq_(entry['disease_name'], '-')


@patch('hope.domain.features.providers.uniprot.get_humsavar')
def test_get_humsavar_entry_not_found(mock_get_humsavar):
    humsavar = 'CBL       P22681     VAR_071042  p.Tyr371His    Unclassified  rs267606706 -'
    mock_get_humsavar.return_value = humsavar

    provider = UniprotFeatureProvider()
    entry = provider._get_humsavar_entry('VAR_999999')

    eq_(entry, None)
