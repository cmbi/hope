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
    eq_(len(features), 3)


@patch('hope.domain.features.providers.interpro.interpro')
@patch('hope.domain.features.providers.interpro.GoTermProvider')
def test_get_features_4nvb(mock_gtp, mock_interpro):
    # XML response from interpro with unrequired data removed.
    test_data = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
        <protein-matches xmlns="http://www.ebi.ac.uk/interpro/resources/schemas/interproscan5">
        <protein>
            <matches>
                <fingerprints-match graphscan=".I.II.II..." evalue="4.3E-27">
                    <signature name="ASPEROXIDASE" desc="Plant ascorbate peroxidase signature" ac="PR00459">
                        <entry type="FAMILY" name="Asc_peroxidase" desc="Plant ascorbate peroxidase" ac="IPR002207">
                            <go-xref category="MOLECULAR_FUNCTION" name="heme binding" id="GO:0020037" db="GO"/>
                            <go-xref category="BIOLOGICAL_PROCESS" name="response to oxidative stress" id="GO:0006979" db="GO"/>
                            <go-xref category="MOLECULAR_FUNCTION" name="peroxidase activity" id="GO:0004601" db="GO"/>
                            <go-xref category="BIOLOGICAL_PROCESS" name="oxidation-reduction process" id="GO:0055114" db="GO"/>
                        </entry>
                        <models>
                            <model name="ASPEROXIDASE" desc="Plant ascorbate peroxidase signature" ac="PR00459"/>
                        </models>
                        <signature-library-release version="42.0" library="PRINTS"/>
                    </signature>
                    <locations>
                        <fingerprints-location score="5.13E-6" pvalue="0.0" motifNumber="4" end="157" start="140"/>
                        <fingerprints-location score="4.49E-8" pvalue="0.0" motifNumber="2" end="97" start="73"/>
                        <fingerprints-location score="9.56E-5" pvalue="0.0" motifNumber="5" end="116" start="98"/>
                        <fingerprints-location score="3.66E-9" pvalue="0.0" motifNumber="7" end="179" start="158"/>
                        <fingerprints-location score="6.27E-8" pvalue="0.0" motifNumber="8" end="55" start="40"/>
                    </locations>
                </fingerprints-match>
                <fingerprints-match graphscan="IiIIi" evalue="2.2E-13">
                    <signature name="PEROXIDASE" desc="Haem peroxidase superfamily signature" ac="PR00458">
                        <entry type="DOMAIN" name="Haem_peroxidase_pln/fun/bac" desc="Haem peroxidase, plant/fungal/bacterial" ac="IPR002016">
                        <go-xref category="MOLECULAR_FUNCTION" name="heme binding" id="GO:0020037" db="GO"/>
                        <go-xref category="BIOLOGICAL_PROCESS" name="response to oxidative stress" id="GO:0006979" db="GO"/>
                        <go-xref category="MOLECULAR_FUNCTION" name="peroxidase activity" id="GO:0004601" db="GO"/>
                        <go-xref category="BIOLOGICAL_PROCESS" name="oxidation-reduction process" id="GO:0055114" db="GO"/>
                    </entry>
                    <models>
                        <model name="PEROXIDASE" desc="Haem peroxidase superfamily signature" ac="PR00458"/>
                    </models>
                    <signature-library-release version="42.0" library="PRINTS"/>
                </signature>
                <locations>
                    <fingerprints-location score="3.57E-7" pvalue="0.0" motifNumber="1" end="179" start="164"/>
                    <fingerprints-location score="2.38E-4" pvalue="0.0" motifNumber="3" end="54" start="40"/>
                    <fingerprints-location score="0.00265" pvalue="0.0" motifNumber="5" end="129" start="117"/>
                    <fingerprints-location score="3.44E-5" pvalue="0.0" motifNumber="4" end="116" start="99"/>
                    <fingerprints-location score="0.0262" pvalue="0.0" motifNumber="2" end="201" start="186"/>
                </locations>
            </fingerprints-match>
            <hmmer3-match score="145.6" evalue="0.0">
                <signature name="peroxidase" desc="Peroxidase" ac="PF00141">
                    <entry type="DOMAIN" name="Haem_peroxidase_pln/fun/bac" desc="Haem peroxidase, plant/fungal/bacterial" ac="IPR002016">
                    <go-xref category="MOLECULAR_FUNCTION" name="heme binding" id="GO:0020037" db="GO"/>
                    <go-xref category="BIOLOGICAL_PROCESS" name="response to oxidative stress" id="GO:0006979" db="GO"/>
                    <go-xref category="MOLECULAR_FUNCTION" name="peroxidase activity" id="GO:0004601" db="GO"/>
                    <go-xref category="BIOLOGICAL_PROCESS" name="oxidation-reduction process" id="GO:0055114" db="GO"/>
                </entry>
                <models>
                    <model name="peroxidase" desc="Peroxidase" ac="PF00141"/>
                </models>
                <signature-library-release version="27.0" library="PFAM"/>
            </signature>
            <locations>
                <hmmer3-location env-start="34" env-end="249" hmm-length="0" hmm-end="230" hmm-start="10" evalue="2.1E-42" score="145.0" end="249" start="34"/>
            </locations>
        </hmmer3-match>
        <patternscan-match>
            <signature name="PEROXIDASE_1" desc="Peroxidases proximal heme-ligand signature." ac="PS00435">
                <entry type="BINDING_SITE" name="Peroxidases_heam-ligand_BS" desc="Peroxidases heam-ligand binding site" ac="IPR019793"/>
                <models>
                    <model name="PEROXIDASE_1" desc="Peroxidases proximal heme-ligand signature." ac="PS00435"/>
                </models>
                <signature-library-release version="20.105" library="PROSITE_PATTERNS"/>
            </signature>
            <locations>
                <patternscan-location level="NONE" end="174" start="164">
                    <alignment>Not available</alignment>
                </patternscan-location>
            </locations>
        </patternscan-match>
        <patternscan-match>
            <signature name="PEROXIDASE_2" desc="Peroxidases active site signature." ac="PS00436">
                <entry type="ACTIVE_SITE" name="Peroxidases_AS" desc="Peroxidase, active site" ac="IPR019794">
                    <go-xref category="MOLECULAR_FUNCTION" name="peroxidase activity" id="GO:0004601" db="GO"/>
                    <go-xref category="BIOLOGICAL_PROCESS" name="oxidation-reduction process" id="GO:0055114" db="GO"/>
                </entry>
                <models>
                    <model name="PEROXIDASE_2" desc="Peroxidases active site signature." ac="PS00436"/>
                </models>
                <signature-library-release version="20.105" library="PROSITE_PATTERNS"/>
            </signature>
            <locations>
                <patternscan-location level="NONE" end="51" start="40">
                    <alignment>Not available</alignment>
                </patternscan-location>
            </locations>
        </patternscan-match>
        <profilescan-match>
            <signature name="PEROXIDASE_4" desc="Plant heme peroxidase family profile." ac="PS50873">
                <entry type="DOMAIN" name="Haem_peroxidase_pln/fun/bac" desc="Haem peroxidase, plant/fungal/bacterial" ac="IPR002016">
                    <go-xref category="MOLECULAR_FUNCTION" name="heme binding" id="GO:0020037" db="GO"/>
                    <go-xref category="BIOLOGICAL_PROCESS" name="response to oxidative stress" id="GO:0006979" db="GO"/>
                    <go-xref category="MOLECULAR_FUNCTION" name="peroxidase activity" id="GO:0004601" db="GO"/>
                    <go-xref category="BIOLOGICAL_PROCESS" name="oxidation-reduction process" id="GO:0055114" db="GO"/>
                </entry>
                <models>
                <model name="PEROXIDASE_4" desc="Plant heme peroxidase family profile." ac="PS50873"/>
                </models>
                <signature-library-release version="20.105" library="PROSITE_PROFILES"/>
                </signature>
            <locations>
                <profilescan-location score="14.58" end="289" start="99">
                    <alignment>Not available</alignment>
                </profilescan-location>
            </locations>
        </profilescan-match>
        <superfamilyhmmer3-match evalue="0.0">
            <signature name="Heme-dependent peroxidases" ac="SSF48113">
                <entry type="FAMILY" name="Haem_peroxidase" desc="Haem peroxidase" ac="IPR010255">
                    <go-xref category="BIOLOGICAL_PROCESS" name="oxidation-reduction process" id="GO:0055114" db="GO"/>
                    <go-xref category="MOLECULAR_FUNCTION" name="peroxidase activity" id="GO:0004601" db="GO"/>
                    <go-xref category="MOLECULAR_FUNCTION" name="heme binding" id="GO:0020037" db="GO"/>
                    <go-xref category="BIOLOGICAL_PROCESS" name="response to oxidative stress" id="GO:0006979" db="GO"/>
                </entry>
                <signature-library-release version="1.75" library="SUPERFAMILY"/>
            </signature>
            <locations>
                <superfamilyhmmer3-location end="272" start="12"/>
            </locations>
        </superfamilyhmmer3-match>
        </matches>
        </protein>
        </protein-matches>
    """
    mock_interpro.run.return_value = test_data

    features = InterproFeatureProvider.get_features("dummy-seq")
    eq_(len(features), 7)


def test_merge_4nvb():
    features = [
        {'ac_code': 'IPR002016',
         'beg': 164,
         'class_': 'domain',
         'end': 179,
         'go_ac_codes': ['GO:0020037', 'GO:0055114', 'GO:0004601',
                         'GO:0006979'],
         'go_terms': [
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'},
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [{'id': 'GO:0003674',
                                            'interesting_parents': [],
                                            'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Haem peroxidase, plant/fungal/bacterial',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002016',
         'beg': 40,
         'class_': 'domain',
         'end': 54,
         'go_ac_codes': ['GO:0020037', 'GO:0055114', 'GO:0004601',
                         'GO:0006979'],
         'go_terms': [
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'},
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [{'id': 'GO:0003674',
                                            'interesting_parents': [],
                                            'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Haem peroxidase, plant/fungal/bacterial',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002016',
         'beg': 117,
         'class_': 'domain',
         'end': 129,
         'go_ac_codes': ['GO:0020037', 'GO:0055114', 'GO:0004601',
                         'GO:0006979'],
         'go_terms': [
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'},
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [{'id': 'GO:0003674',
                                            'interesting_parents': [],
                                            'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Haem peroxidase, plant/fungal/bacterial',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002016',
         'beg': 99,
         'class_': 'domain',
         'end': 116,
         'go_ac_codes': ['GO:0020037', 'GO:0055114', 'GO:0004601',
                         'GO:0006979'],
         'go_terms': [
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'},
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [{'id': 'GO:0003674',
                                            'interesting_parents': [],
                                            'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Haem peroxidase, plant/fungal/bacterial',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002016',
         'beg': 186,
         'class_': 'domain',
         'end': 201,
         'go_ac_codes': ['GO:0020037', 'GO:0055114', 'GO:0004601',
                         'GO:0006979'],
         'go_terms': [
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'},
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [{'id': 'GO:0003674',
                                            'interesting_parents': [],
                                            'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Haem peroxidase, plant/fungal/bacterial',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002207',
         'beg': 140,
         'class_': 'domain',
         'end': 157,
         'go_ac_codes': ['GO:0006979', 'GO:0004601', 'GO:0055114',
                         'GO:0020037'],
         'go_terms': [
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [{'id': 'GO:0003674',
                                            'interesting_parents': [],
                                            'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'},
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'}],
         'note': 'Plant ascorbate peroxidase',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002207',
         'beg': 73,
         'class_': 'domain',
         'end': 97,
         'go_ac_codes': ['GO:0006979', 'GO:0004601', 'GO:0055114',
                         'GO:0020037'],
         'go_terms': [
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [{'id': 'GO:0003674',
                                            'interesting_parents': [],
                                            'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'},
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'}],
         'note': 'Plant ascorbate peroxidase',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002207',
         'beg': 98,
         'class_': 'domain',
         'end': 116,
         'go_ac_codes': ['GO:0006979', 'GO:0004601', 'GO:0055114',
                         'GO:0020037'],
         'go_terms': [
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [
                       {'id': 'GO:0003674',
                        'interesting_parents': [],
                        'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'},
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'}],
         'note': 'Plant ascorbate peroxidase',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002207',
         'beg': 158,
         'class_': 'domain',
         'end': 179,
         'go_ac_codes': ['GO:0006979', 'GO:0004601', 'GO:0055114',
                         'GO:0020037'],
         'go_terms': [
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [
                       {'id': 'GO:0003674',
                        'interesting_parents': [],
                        'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'},
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'}],
         'note': 'Plant ascorbate peroxidase',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002207',
         'beg': 40,
         'class_': 'domain',
         'end': 55,
         'go_ac_codes': ['GO:0006979', 'GO:0004601', 'GO:0055114',
                         'GO:0020037'],
         'go_terms': [
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [
                       {'id': 'GO:0003674',
                        'interesting_parents': [],
                        'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'},
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'}],
         'note': 'Plant ascorbate peroxidase',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002016',
         'beg': 34,
         'class_': 'domain',
         'end': 249,
         'go_ac_codes': ['GO:0020037', 'GO:0055114', 'GO:0004601',
                         'GO:0006979'],
         'go_terms': [
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'},
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [
                       {'id': 'GO:0003674',
                        'interesting_parents': [],
                        'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Haem peroxidase, plant/fungal/bacterial',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR019794',
         'beg': 40,
         'class_': 'domain',
         'end': 51,
         'go_ac_codes': ['GO:0004601', 'GO:0055114'],
         'go_terms': [
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [
                       {'id': 'GO:0003674',
                        'interesting_parents': [],
                        'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Peroxidase, active site',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR019793',
         'beg': 164,
         'class_': 'domain',
         'end': 174,
         'go_ac_codes': [],
         'go_terms': [],
         'note': 'Peroxidases heam-ligand binding site',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR002016',
         'beg': 99,
         'class_': 'domain',
         'end': 289,
         'go_ac_codes': ['GO:0020037', 'GO:0055114', 'GO:0004601',
                         'GO:0006979'],
         'go_terms': [
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'},
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [
                       {'id': 'GO:0003674',
                        'interesting_parents': [],
                        'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Haem peroxidase, plant/fungal/bacterial',
         'source': 'interpro',
         'type_': 'INTERPRO'},
        {'ac_code': 'IPR010255',
         'beg': 12,
         'class_': 'domain',
         'end': 272,
         'go_ac_codes': ['GO:0055114', 'GO:0006979', 'GO:0020037',
                         'GO:0004601'],
         'go_terms': [
             {'id': 'GO:0020037',
              'interesting_parents': [
                  {'id': 'GO:0046906',
                   'interesting_parents': [
                       {'id': 'GO:0005488',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'binding'}],
                   'name': 'tetrapyrrole binding'}],
              'name': 'heme binding'},
             {'id': 'GO:0004601',
              'interesting_parents': [
                  {'id': 'GO:0016209',
                   'interesting_parents': [
                       {'id': 'GO:0003674',
                        'interesting_parents': [],
                        'name': 'molecular_function'}],
                   'name': 'antioxidant activity'},
                  {'id': 'GO:0016491',
                   'interesting_parents': [
                       {'id': 'GO:0003824',
                        'interesting_parents': [{'id': 'GO:0003674',
                                                 'interesting_parents': [],
                                                 'name': 'molecular_function'}],
                        'name': 'catalytic activity'}],
                   'name': 'oxidoreductase activity'}],
              'name': 'peroxidase activity'}],
         'note': 'Haem peroxidase',
         'source': 'interpro',
         'type_': 'INTERPRO'},
    ]

    features = InterproFeatureProvider._merge(features)
    eq_(len(filter(lambda f: f['ac_code'] == 'IPR002016', features)), 1)
    eq_(len(filter(lambda f: f['ac_code'] == 'IPR019794', features)), 1)
    eq_(len(filter(lambda f: f['ac_code'] == 'IPR019793', features)), 1)
    eq_(len(filter(lambda f: f['ac_code'] == 'IPR010255', features)), 1)
    eq_(len(filter(lambda f: f['ac_code'] == 'IPR002207', features)), 3)
