from mock import patch
from nose.tools import eq_, ok_

from hope.domain.features.providers.interpro import InterproFeatureProvider


@patch('hope.domain.features.providers.interpro.interpro')
@patch('hope.domain.features.providers.interpro.GoTermProvider')
def test_get_features(mock_gtp, mock_interpro):
    # XML response from interpro with unrequired data removed.
    test_data = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
        <protein-matches
            xmlns="http://www.ebi.ac.uk/interpro/resources/schemas/interproscan5">
            <protein>
                <xref id="EMBOSS_001"/>
                <matches>
                    <fingerprints-match>
                        <signature>
                            <entry desc="Thionin" ac="IPR001010">
                                <go-xref id="GO:0006952"/>
                            </entry>
                        </signature>
                        <locations>
                            <fingerprints-location start="2" end="20"/>
                            <fingerprints-location start="25" end="44"/>
                        </locations>
                    </fingerprints-match>
                    <hmmer3-match>
                        <signature>
                            <entry desc="Thionin" ac="IPR001010">
                                <go-xref id="GO:0006952"/>
                            </entry>
                        </signature>
                        <locations>
                            <hmmer3-location start="2" end="46"/>
                        </locations>
                    </hmmer3-match>
                    <patternscan-match>
                        <signature>
                            <entry desc="Thionin" ac="IPR001010">
                                <go-xref id="GO:0006952"/>
                            </entry>
                        </signature>
                        <locations>
                            <patternscan-location start="3" end="16"/>
                        </locations>
                    </patternscan-match>
                </matches>
            </protein>
        </protein-matches>
        """
    mock_interpro.run.return_value = test_data

    test_data2 = {
        'id': 'GO:0070283',
        'interesting_parents': [
            {'id': 'GO:0003824',
             'interesting_parents': [
                 {'id': 'GO:0003674',
                  'interesting_parents': [],
                  'name': 'GO:0003674'}],
             'name': 'GO:0003824'}],
        'name': 'GO:0070283'}
    mock_gtp.return_value.get_filtered_go_term.return_value = test_data2

    features = InterproFeatureProvider.get_features("dummy_sequence")
    eq_(len(features), 1)
    eq_(features[0]['beg'], 2)
    eq_(features[0]['end'], 46)
    eq_(features[0]['go_ac_codes'], ['GO:0006952'])
    ok_('go_terms' in features[0])
