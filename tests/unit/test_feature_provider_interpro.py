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


@patch('hope.domain.features.providers.interpro.interpro')
@patch('hope.domain.features.providers.interpro.GoTermProvider')
def test_get_features_3m6r(mock_gtp, mock_interpro):
    # XML response from interpro with unrequired data removed.
    test_data = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
    <protein-matches
      xmlns="http://www.ebi.ac.uk/interpro/resources/schemas/interproscan5">
      <protein>
          <matches>
              <fingerprints-match>
                  <signature>
                      <entry desc="Formylmethionine deformylase" ac="IPR000181">
                        <go-xref id="GO:0005506"/>
                        <go-xref id="GO:0042586"/>
                      </entry>
                  </signature>
                  <locations>
                      <fingerprints-location end="59" start="30"/>
                      <fingerprints-location end="149" start="120"/>
                      <fingerprints-location end="119" start="101"/>
                      <fingerprints-location end="100" start="89"/>
                  </locations>
              </fingerprints-match>
              <hmmer3-match>
                  <signature>
                      <entry desc="Formylmethionine deformylase" ac="IPR000181">
                        <go-xref id="GO:0005506"/>
                        <go-xref id="GO:0042586"/>
                      </entry>
                  </signature>
                  <locations>
                      <hmmer3-location end="698" start="541"/>
                      <hmmer3-location end="518" start="361"/>
                      <hmmer3-location end="338" start="181"/>
                      <hmmer3-location end="158" start="1"/>
                  </locations>
              </hmmer3-match>
              <panther-match>
                  <signature>
                      <entry desc="Formylmethionine deformylase" ac="IPR000181">
                        <go-xref id="GO:0005506"/>
                        <go-xref id="GO:0042586"/>
                      </entry>
                  </signature>
                  <locations>
                      <panther-location end="264" start="1"/>
                  </locations>
              </panther-match>
              <profilescan-match>
                  <signature>
                      <entry desc="Formylmethionine deformylase" ac="IPR000181">
                        <go-xref id="GO:0005506"/>
                        <go-xref id="GO:0042586"/>
                      </entry>
                  </signature>
                  <locations>
                    <profilescan-location score="26.911" end="342" start="179">
                    </profilescan-location>
                  </locations>
              </profilescan-match>
              <profilescan-match>
                  <signature>
                      <entry desc="Formylmethionine deformylase" ac="IPR000181">
                        <go-xref id="GO:0005506"/>
                        <go-xref id="GO:0042586"/>
                      </entry>
                  </signature>
                  <locations>
                      <profilescan-location score="25.064" end="162" start="2">
                      </profilescan-location>
                  </locations>
              </profilescan-match>
              <profilescan-match>
                  <signature>
                      <entry desc="Formylmethionine deformylase" ac="IPR000181">
                        <go-xref id="GO:0005506"/>
                        <go-xref id="GO:0042586"/>
                      </entry>
                  </signature>
                  <locations>
                    <profilescan-location score="26.911" end="522" start="359">
                    </profilescan-location>
                  </locations>
              </profilescan-match>
              <profilescan-match>
                  <signature>
                    <entry desc="Formylmethionine deformylase" ac="IPR000181">
                      <go-xref id="GO:0005506"/>
                      <go-xref id="GO:0042586"/>
                    </entry>
                  </signature>
                  <locations>
                    <profilescan-location score="26.911" end="702" start="539">
                    </profilescan-location>
                  </locations>
              </profilescan-match>
          </matches>
      </protein>
    </protein-matches>
    """
    mock_interpro.run.return_value = test_data

    test_go_data1 = {
        'id': 'GO:0005506',
        'interesting_parents': [{
            'id': 'GO:0043167',
            'interesting_parents': [{
                'id': 'GO:0005488',
                'interesting_parents': [{
                    'id': 'GO:0003674',
                    'interesting_parents': [],
                    'name': 'molecular_function'}],
                'name': 'binding'}],
            'name': 'ion binding'}],
        'name': 'iron ion binding'}

    test_go_data2 = {
        'id': 'GO:0042586',
        'interesting_parents': [{
            'id': 'GO:0016787',
            'interesting_parents': [{
                'id': 'GO:0003824',
                'interesting_parents': [{
                    'id': 'GO:0003674',
                    'interesting_parents': [],
                    'name': 'molecular_function'}],
                'name': 'catalytic activity'}],
            'name': 'hydrolase activity'}],
        'name': 'peptide deformylase activity'}

    mock_gtp.return_value.get_filtered_go_term.side_effect = [
        test_go_data1, test_go_data2, test_go_data1, test_go_data2,
        test_go_data1, test_go_data2, test_go_data1, test_go_data2,
        test_go_data1, test_go_data2, test_go_data1, test_go_data2,
        test_go_data1, test_go_data2,
    ]

    features = InterproFeatureProvider.get_features(
        "MEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDMIGLSAPQVGLNVQLMVFNPAGEPGE" +
        "GKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRPQSVKIDARDITGERFSISLSRLPARIFQ" +
        "HEYDHLEGVLFFDRMTDQVLDSIREELEALEKKYEEKTGLPSPERVEAMEIVEYPDPILRAKNKRI" +
        "DIFDENLKNLVDAMFDVMYKTDMIGLSAPQVGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKL" +
        "VPFDEGCLSFPGIYAEVVRPQSVKIDARDITGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQ" +
        "VLDSIREELEALEKKYEEKTGLPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVM" +
        "YKTDMIGLSAPQVGLNVQLMVFNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVV" +
        "RPQSVKIDARDITGERFSISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIREELEALEKKYEE" +
        "KTGLPSPERVEAMEIVEYPDPILRAKNKRIDIFDENLKNLVDAMFDVMYKTDMIGLSAPQVGLNVQ" +
        "LMVFNPAGEPGEGKEIVLVNPKIKKYSDKLVPFDEGCLSFPGIYAEVVRPQSVKIDARDITGERFS" +
        "ISLSRLPARIFQHEYDHLEGVLFFDRMTDQVLDSIREELEALEKKYEEKTGLPSPERVEA")
    eq_(len(features), 6)
