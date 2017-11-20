import requests
import xml.etree.ElementTree as ET

from hope.services.uniprot import uniprot
from hope.services.mrs import mrs_blast
from hope.domain.method import _pick_best_sprot_uniprot_hit, is_swissprot_good_enough


def find_domains(user_sequence):

    # We're not trembl-blasting large multi-domain sequences!
    results = mrs_blast.blast(user_sequence, "sprot")

    # Select best hit:
    best = None
    for hit in results['hits']:
        if best is None:
            best = hit
        else:
            best = _pick_best_sprot_uniprot_hit(best, hit)

    if is_swissprot_good_enough(best):
        domains = []

        ns_map = {'u': 'http://uniprot.org/uniprot'}
        uniprot_xml = uniprot.get_dataset_entry('uniprot', ac_code)
        root = ET.fromstring(uniprot_xml)
        for feature_elem in root.findall('./u:entry/u:feature', namespaces=ns_map):
            if feature_elem.get('type').upper() == 'DOMAIN':

                description = feature_elem.get('description')
                for location_elem in feature_elem.findall('location', namespaces=ns_map):
                    begin_elem = location_elem.find('begin', namespaces=ns_map)
                    end_elem = location_elem.find('end', namespaces=ns_map)

                    domain = {'start': int(begin_elem.get('position')),
                              'end': int(end_elem.get('position')),
                              'description': description}

                    domains.append(domain)

        return domains
    else:
        return []
