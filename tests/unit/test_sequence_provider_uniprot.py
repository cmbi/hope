from mock import patch
from nose.tools import eq_

from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider


@patch('hope.domain.sequence.providers.uniprot.uniprot')
def test_get_sequence(mock_uniprot):
    test_data = """<?xml version='1.0' encoding='UTF-8'?>
        <uniprot xmlns="http://uniprot.org/uniprot"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="http://uniprot.org/uniprot
                 http://www.uniprot.org/support/docs/uniprot.xsd">
            <entry dataset="Swiss-Prot" created="1986-07-21"
                   modified="2014-10-29" version="92">
                <accession>P01542</accession>
                <name>CRAM_CRAAB</name>
                <sequence length="46" mass="4736" checksum="919E68AF159EF722"
                          modified="2000-05-30" version="2">
                    TTCCPSIVARSNFNVCRLPGTPEALCATYTGCIIIPGATCPGDYAN
                </sequence>
            </entry>
        </uniprot>
    """

    mock_uniprot.get_dataset_entry.return_value = test_data
    provider = UniprotSequenceProvider()
    sequence = provider.get_sequence('P01542')
    eq_(sequence, 'TTCCPSIVARSNFNVCRLPGTPEALCATYTGCIIIPGATCPGDYAN')
