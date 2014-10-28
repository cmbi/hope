from mock import patch
from nose.tools import eq_

from hope.domain.features.providers.interpro import InterproFeatureProvider


@patch('hope.domain.features.providers.interpro.interpro')
def test_get_features(mock_interpro):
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

    provider = InterproFeatureProvider()
    features = provider.get_features("dummy_sequence")
    eq_(len(features), 1)
    eq_(features[0].start, 2)
    eq_(features[0].end, 46)
    eq_(features[0].properties['go_ac_codes'], ['GO:0006952'])
