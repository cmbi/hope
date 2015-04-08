import xml.etree.ElementTree as ET

from mock import patch
from nose.tools import eq_

from hope.domain.models import get_aa_for_letter
from hope.domain.features.providers.uniprot import UniprotFeatureProvider


@patch('hope.domain.features.providers.uniprot.humsavar')
def test_get_humsavar_entry(mock_humsavar):
    humsavar = 'CBL       P22681     VAR_071042  p.Tyr371His    Unclassified  rs267606706 -'
    mock_humsavar.get_humsavar.return_value = humsavar

    entry = UniprotFeatureProvider._get_humsavar_entry('VAR_071042')

    eq_(entry['main_gene_name'], 'CBL')
    eq_(entry['swiss_prot_ac'], 'P22681')
    eq_(entry['ft_id'], 'VAR_071042')
    eq_(entry['aa_change'], 'Tyr371His')
    eq_(entry['type_of_variant'], 'Unclassified')
    eq_(entry['db_snp'], 'rs267606706')
    eq_(entry['disease_name'], '-')


@patch('hope.domain.features.providers.uniprot.humsavar')
def test_get_humsavar_entry_not_found(mock_humsavar):
    humsavar = 'CBL       P22681     VAR_071042  p.Tyr371His    Unclassified  rs267606706 -'
    mock_humsavar.get_humsavar.return_value = humsavar

    entry = UniprotFeatureProvider._get_humsavar_entry('VAR_999999')

    eq_(entry, None)


def test_get_references():
    # This is partial data from P22681. Data not required for the test has been
    # removed.
    test_data = """<?xml version="1.0" encoding="UTF-8"?>
        <uniprot xmlns="http://uniprot.org/uniprot"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="">
        <entry dataset="Swiss-Prot"
               created="1991-08-01"
               modified="2014-10-01"
               version="178">
            <reference key="1">
                <citation type="journal article" date="1991" name="Oncogene"
                          volume="6" first="653" last="657">
                    <title></title>
                    <authorList>
                    <person name="Blake T.J."/>
                    <person name="Shapiro M."/>
                    <person name="Morse H.C. III"/>
                    <person name="Langdon W.Y."/>
                    </authorList>
                    <dbReference type="PubMed" id="2030914"/>
                </citation>
                <scope>NUCLEOTIDE SEQUENCE [MRNA]</scope>
            </reference>
            <reference key="2">
                <citation type="journal article" date="2004" name="Genome Res."
                          volume="14" first="2121" last="2127">
                    <title></title>
                    <authorList>
                    <consortium name="The MGC Project Team"/>
                    </authorList>
                    <dbReference type="PubMed" id="15489334"/>
                    <dbReference type="DOI" id="10.1101/gr.2596504"/>
                </citation>
                <scope>NUCLEOTIDE SEQUENCE [LARGE SCALE MRNA]</scope>
            </reference>
        </entry>
        </uniprot>
    """
    ns_map = {'u': 'http://uniprot.org/uniprot'}
    root = ET.fromstring(test_data)

    references = UniprotFeatureProvider._get_references(root, ns_map)

    eq_(len(references), 2)
    eq_(references[1], 'PubMed:2030914')
    eq_(references[2], '10.1101/gr.2596504')


def test_get_references_no_dbreferences():
    # This is partial data from A0A024VNH4. Data not required for the test has
    # been removed.
    test_data = """<?xml version="1.0" encoding="UTF-8"?>
        <uniprot xmlns="http://uniprot.org/uniprot"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="">
        <entry dataset="TrEMBL"
               created="2014-07-09"
               modified="2014-10-01"
               version="2">
            <reference key="1">
                <citation type="submission" date="2013-02"
                          db="EMBL/GenBank/DDBJ databases">
                    <title></title>
                    <authorList>
                    </authorList>
                </citation>
                <scope>NUCLEOTIDE SEQUENCE</scope>
            </reference>
        </entry>
        </uniprot>
    """
    ns_map = {'u': 'http://uniprot.org/uniprot'}
    root = ET.fromstring(test_data)

    references = UniprotFeatureProvider._get_references(root, ns_map)

    eq_(len(references), 0)


@patch('hope.domain.features.providers.uniprot.uniprot')
def test_get_features_p22681(mock_uniprot):
    # This is partial data from P22681. Data not required for the test has been
    # removed and some data has been changed to suit the test.
    test_data = """<?xml version="1.0" encoding="UTF-8"?>
        <uniprot xmlns="http://uniprot.org/uniprot"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="">
        <entry dataset="Swiss-Prot"
               created="1991-08-01"
               modified="2014-10-01"
               version="178">
            <reference key="1">
                <citation type="journal article" date="1991" name="Oncogene"
                          volume="6" first="653" last="657">
                    <title></title>
                    <authorList>
                    <person name="Blake T.J."/>
                    <person name="Shapiro M."/>
                    <person name="Morse H.C. III"/>
                    <person name="Langdon W.Y."/>
                    </authorList>
                    <dbReference type="PubMed" id="2030914"/>
                </citation>
                <scope>NUCLEOTIDE SEQUENCE [MRNA]</scope>
            </reference>
            <reference key="2">
                <citation type="journal article" date="2004" name="Genome Res."
                          volume="14" first="2121" last="2127">
                    <title></title>
                    <authorList>
                    <consortium name="The MGC Project Team"/>
                    </authorList>
                    <dbReference type="PubMed" id="15489334"/>
                    <dbReference type="DOI" id="10.1101/gr.2596504"/>
                </citation>
                <scope>NUCLEOTIDE SEQUENCE [LARGE SCALE MRNA]</scope>
            </reference>
            <feature type="sequence conflict" description="In Ref. 1; CAA40393."
                     ref="1" evidence="44">
                <original>S</original>
                <variation>T</variation>
                <location>
                    <position position="15"/>
                </location>
            </feature>
            <feature type="sequence conflict" description=""
                     ref="1 2" evidence="44">
                <original>S</original>
                <variation>T</variation>
                <location>
                    <position position="15"/>
                </location>
            </feature>
        </entry>
        </uniprot>
    """
    mock_uniprot.get_dataset_entry.return_value = test_data

    features = UniprotFeatureProvider.get_features('P22681')
    eq_(len(features), 2)
    eq_(features[0]['type_'], 'SEQUENCE_CONFLICT')
    eq_(features[0]['references'], 'PubMed:2030914')
    eq_(features[0]['variation'], 'T')
    eq_(features[1]['type_'], 'SEQUENCE_CONFLICT')
    eq_(features[1]['references'],
        'PubMed:2030914 ; 10.1101/gr.2596504')
    eq_(features[1]['variation'], 'T')


@patch('hope.domain.features.providers.uniprot.humsavar')
@patch('hope.domain.features.providers.uniprot.uniprot')
def test_get_features_sequence_variant(mock_uniprot, mock_humsavar):
    # This is partial data from P22681. Data not required for the test has been
    # removed and some data has been changed to suit the test.
    test_data = """<?xml version="1.0" encoding="UTF-8"?>
        <uniprot xmlns="http://uniprot.org/uniprot"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="">
        <entry dataset="Swiss-Prot"
               created="1991-08-01"
               modified="2014-10-01"
               version="178">
            <reference key="1">
                <citation type="journal article" date="1991" name="Oncogene"
                          volume="6" first="653" last="657">
                    <title></title>
                    <authorList>
                    <person name="Blake T.J."/>
                    <person name="Shapiro M."/>
                    <person name="Morse H.C. III"/>
                    <person name="Langdon W.Y."/>
                    </authorList>
                    <dbReference type="PubMed" id="2030914"/>
                </citation>
                <scope>NUCLEOTIDE SEQUENCE [MRNA]</scope>
            </reference>
            <reference key="2">
                <citation type="journal article" date="2004" name="Genome Res."
                          volume="14" first="2121" last="2127">
                    <title></title>
                    <authorList>
                    <consortium name="The MGC Project Team"/>
                    </authorList>
                    <dbReference type="PubMed" id="15489334"/>
                    <dbReference type="DOI" id="10.1101/gr.2596504"/>
                </citation>
                <scope>NUCLEOTIDE SEQUENCE [LARGE SCALE MRNA]</scope>
            </reference>
            <feature type="sequence variant"
                     description="Found in patients with acute myeloid leukemia; unknown pathological significance."
                     id="VAR_071040" evidence="48">
                <original>K</original>
                <variation>R</variation>
                <location>
                    <position position="287"/>
                </location>
            </feature>
        </entry>
        </uniprot>
    """
    mock_uniprot.get_dataset_entry.return_value = test_data
    humsavar = "CBL       P22681     VAR_071040  p.Lys287Arg    Unclassified  -           -"
    mock_humsavar.get_humsavar.return_value = humsavar

    features = UniprotFeatureProvider.get_features('P22681')
    eq_(len(features), 1)
    eq_(features[0]['type_'], 'EXPASY_VARIANT')
    eq_(features[0]['references'], '')
    eq_(features[0]['variation'], 'R')
    eq_(features[0]['beg'], 287)
    eq_(features[0]['end'], 287)
    eq_(features[0]['severity'], 'UNCLASSIFIED')


@patch('hope.domain.features.providers.uniprot.uniprot')
def test_get_features_position_value_unknown(mock_uniprot):
    # This is partial data from P22681. Data not required for the test has been
    # removed and some data has been changed to suit the test.
    test_data = """<?xml version="1.0" encoding="UTF-8"?>
        <uniprot xmlns="http://uniprot.org/uniprot"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="">
        <entry dataset="Swiss-Prot"
               created="1991-08-01"
               modified="2014-10-01"
               version="178">
            <feature type="signal peptide" evidence="5">
                <location>
                    <begin position="1"/>
                    <end status="unknown"/>
                </location>
            </feature>
            <feature type="propeptide" description="Activation peptide"
                     id="PRO_0000025930">
                <location>
                    <begin status="unknown"/>
                    <end position="124"/>
                </location>
            </feature>
            <feature type="chain" description="Plasmepsin-2"
                     id="PRO_0000025931">
                <location>
                    <begin position="125"/>
                    <end position="453"/>
                </location>
            </feature>
            <feature type="active site" evidence="6">
                <location>
                    <position position="158"/>
                </location>
            </feature>
        </entry>
        </uniprot>
    """
    mock_uniprot.get_dataset_entry.return_value = test_data

    features = UniprotFeatureProvider.get_features('P46925')
    eq_(len(features), 1)
    eq_(features[0]['beg'], 158)
    eq_(features[0]['end'], 158)


@patch('hope.domain.features.providers.uniprot.uniprot')
def test_get_features_disulfid_bond(mock_uniprot):
    test_xml = """<?xml version='1.0' encoding='UTF-8'?>
        <uniprot xmlns="http://uniprot.org/uniprot"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="http://uniprot.org/uniprot http://www.uniprot.org/support/docs/uniprot.xsd">
            <entry dataset="Swiss-Prot" created="1986-07-21"
                   modified="2015-01-07" version="94">
                <accession>P01542</accession>
                <name>CRAM_CRAAB</name>
                <feature type="disulfide bond" evidence="3">
                    <location>
                        <begin position="16"/>
                        <end position="26"/>
                    </location>
                </feature>
            </entry>
        </uniprot>"""
    mock_uniprot.get_dataset_entry.return_value = test_xml
    features = UniprotFeatureProvider.get_features('CRAM_CRAAB')
    eq_(len(features), 1)
    eq_(features[0]['pos_from'], 16)
    eq_(features[0]['pos_to'], 26)


@patch('hope.domain.features.providers.uniprot.UniprotFeatureProvider._get_humsavar_entry')
@patch('hope.domain.features.providers.uniprot.uniprot')
def test_get_features_p00439(mock_uniprot, mock_get_humsavar_entry):
    # This is partial data from P00439. Data not required for the test has been
    # removed and some data has been changed to suit the test.
    test_data = """<?xml version="1.0" encoding="UTF-8"?>
        <uniprot xmlns="http://uniprot.org/uniprot"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="">
          <entry dataset="Swiss-Prot"
                 created="1986-07-20"
                 modified="2015-03-03"
                 version="196">

            <feature type="sequence variant"
                     description="In HPA."
                     id="VAR_011569">
              <original>H</original>
              <variation>D</variation>
              <location>
                <position position="170"/>
              </location>
            </feature>
            <feature type="sequence variant"
                     description="In PKU; does not affect oligomerization."
                     id="VAR_068001"
                     evidence="15 25">
              <original>H</original>
              <variation>Q</variation>
              <location>
                <position position="170"/>
              </location>
            </feature>
            <feature type="sequence variant"
                     description="In PKU."
                     id="VAR_000907">
              <original>H</original>
              <variation>R</variation>
              <location>
                <position position="170"/>
              </location>
            </feature>
          </entry>
        </uniprot>
    """
    mock_uniprot.get_dataset_entry.return_value = test_data

    from hope.services.uniprot import humsavar
    from hope.default_settings import HUMSAVAR_URL, UNIPROT_OUTPUT_DIR
    humsavar.url = HUMSAVAR_URL
    humsavar.output_dir = UNIPROT_OUTPUT_DIR

    def get_response(k, *args, **kwargs):
        r_map = {
            'VAR_011569': {
                'db_snp': '-', 'ft_id': 'VAR_011569',
                'type_of_variant': 'Disease', 'swiss_prot_ac': 'P00439',
                'disease_name': 'Hyperphenylalaninemia (HPA) [MIM:261600]',
                'main_gene_name': 'PAH', 'aa_change': 'His170Asp'
            },
            'VAR_068001': {
                'db_snp': '-', 'ft_id': 'VAR_068001',
                'type_of_variant': 'Disease', 'swiss_prot_ac': 'P00439',
                'disease_name': 'Phenylketonuria (PKU) [MIM:261600]',
                'main_gene_name': 'PAH', 'aa_change': 'His170Gln'},
            'VAR_000907': {
                'db_snp': '-', 'ft_id': 'VAR_000907',
                'type_of_variant': 'Disease', 'swiss_prot_ac': 'P00439',
                'disease_name': 'Phenylketonuria (PKU) [MIM:261600]',
                'main_gene_name': 'PAH', 'aa_change': 'His170Arg'},
        }
        return r_map.get(k)
    mock_get_humsavar_entry.side_effect = get_response

    features = UniprotFeatureProvider.get_features('P00439')
    eq_(len(features), 3)
    eq_(features[0]['type_'], 'EXPASY_VARIANT')
    eq_(features[0]['variation'], 'D')
    eq_(features[0]['mutant'], get_aa_for_letter('D'))
    eq_(features[1]['type_'], 'EXPASY_VARIANT')
    eq_(features[1]['variation'], 'Q')
    eq_(features[1]['mutant'], get_aa_for_letter('Q'))
    eq_(features[2]['type_'], 'EXPASY_VARIANT')
    eq_(features[2]['variation'], 'R')
    eq_(features[2]['mutant'], get_aa_for_letter('R'))
