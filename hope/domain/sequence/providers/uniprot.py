import logging
import re
import xml.etree.ElementTree as ET

from hope.services.uniprot import uniprot


_log = logging.getLogger(__name__)


class UniprotSequenceProvider(object):
    @staticmethod
    def get_sequence(uniprot_id):
        """
        Gets the sequence from uniprot for the given :param:`uniprot_id`.

        A uniprot id can be either the entry name (e.g. CBL_HUMAN) or the
        accession code (e.g. P22681).
        """
        uniprot_xml = uniprot.get_dataset_entry('uniprot', uniprot_id)

        ns_map = {'u': 'http://uniprot.org/uniprot'}
        root = ET.fromstring(uniprot_xml)
        sequence_elem = root.find('u:entry/u:sequence', namespaces=ns_map)

        # The sequence can span multiple lines in the xml which results in
        # whitespace characters in the output.
        sequence = re.sub(r'\s+', '', sequence_elem.text)

        return sequence
