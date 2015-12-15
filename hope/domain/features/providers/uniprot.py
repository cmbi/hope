import logging
import re
import xml.etree.ElementTree as ET

from hope.domain.models import get_aa_for_code
from hope.domain.factory import make_contact_feature, make_range_feature
from hope.services.uniprot import uniprot, humsavar


_log = logging.getLogger(__name__)


class UniprotFeatureProvider(object):
    @staticmethod
    def get_features(ac_code):
        _log.info("Getting features for '{}' from uniprot".format(ac_code))
        assert ac_code is not None

        # UpperCase the name to prevent duplicate retrieval
        ac_code = ac_code.upper()

        ns_map = {'u': 'http://uniprot.org/uniprot'}
        uniprot_xml = uniprot.get_dataset_entry('uniprot', ac_code)
        root = ET.fromstring(uniprot_xml)

        # Get references
        references = UniprotFeatureProvider._get_references(root, ns_map)

        # Create features
        features = []
        for feature_elem in root.findall('./u:entry/u:feature',
                                         namespaces=ns_map):
            # Get type
            type_ = re.sub(r'\W', '_', feature_elem.get('type').upper())
            _log.debug("Found {} feature".format(type_))

            # Get Location
            #
            # The location is either a begin and end element, or a single
            # position element, with location as the parent.
            location_elem = feature_elem.find('u:location', namespaces=ns_map)
            assert location_elem is not None
            position_elem = location_elem.find('u:position', namespaces=ns_map)
            is_range_based = False
            if position_elem is not None:
                beg = int(position_elem.get('position'))
                end = beg
            else:
                beg_elem = location_elem.find('u:begin', namespaces=ns_map)
                end_elem = location_elem.find('u:end', namespaces=ns_map)

                # If there is no begin or end element, or those elements have
                # no position attribute, skip this feature.
                if beg_elem is None or end_elem is None:
                    _log.debug("Position unknown; skipping.")
                    continue
                beg_attr = beg_elem.get('position')
                end_attr = end_elem.get('position')
                if beg_attr is None or end_attr is None:
                    _log.debug("Position unknown; skipping.")
                    continue

                beg = int(beg_elem.get('position'))
                end = int(end_elem.get('position'))
                is_range_based = True


            # Get optional values
            feature_id = feature_elem.get('id')
            desc = feature_elem.get('description')
            variation = feature_elem.findtext('u:variation', namespaces=ns_map)
            ref = feature_elem.get('ref', None)
            if ref is not None:
                ref_keys = map(int, ref.split(' '))
                ref_keys = filter(lambda x: x in references.keys(), ref_keys)
                refs = ' ; '.join(v for k, v in references.iteritems()
                                  if k in ref_keys)
            else:
                refs = ''

            # Sequence variants can be parsed from humsavar; otherwise, create
            # the feature here.
            if type_ == 'SEQUENCE_VARIANT':
                if is_range_based:
                    # Skip range based sequence variant features as humsavar
                    # won't have a record of it.
                    _log.debug("Skipping range feature. Won't be in humsavar")
                    continue

                if feature_id is not None and feature_id[0:4] == 'VAR_':
                    entry = UniprotFeatureProvider._get_humsavar_entry(
                        feature_id)

                    if entry is not None:
                        # DISEASE types have the name of the disease.
                        if entry['type_of_variant'].upper() == 'DISEASE':
                            desc = entry['disease_name']

                        feature = make_range_feature(
                            'EXPASY_VARIANT', 'uniprot', beg, end)
                        feature['note'] = desc
                        feature['variation'] = variation
                        feature['references'] = refs
                        feature['feature_id'] = feature_id
                        feature['mutant'] = get_aa_for_code(
                            entry['aa_change'][-3:])
                        feature['severity'] = entry['type_of_variant'].upper()
                        features.append(feature)
                        continue

            if type_ == 'DISULFIDE_BOND':
                feature = make_contact_feature(type_, 'uniprot', beg, end)
            else:
                feature = make_range_feature(type_, 'uniprot', beg, end)

            if feature is not None:
                feature['note'] = desc
                feature['variation'] = variation
                feature['references'] = refs
                feature['feature_id'] = feature_id
                features.append(feature)
        return features

    @staticmethod
    def _get_references(root, ns_map):
        references = {}
        for ref_elem in root.findall('./u:entry/u:reference',
                                     namespaces=ns_map):
            key = int(ref_elem.get('key'))
            # Iterate over the references, setting doi to the correct value
            # for the type. The order of the types are in ascending priority
            # order; that is, DOI beats PUBMED beats MEDLINE.
            doi = None
            for db_ref_elem in ref_elem.findall('./u:citation/u:dbReference',
                                                namespaces=ns_map):
                type_ = db_ref_elem.get('type')
                id_ = db_ref_elem.get('id')
                if type_.upper() == 'MEDLINE':
                    doi = type_ + ':' + id_
                if type_.upper() == 'PUBMED':
                    doi = type_ + ':' + id_
                if type_.upper() == 'DOI':
                    doi = id_
                    break
            if doi is not None:
                references[key] = doi
        return references

    @staticmethod
    def _get_humsavar_entry(feature_id):
        _log.info("Getting humsavar entry for '{}'".format(feature_id))

        humsavar_text = humsavar.get_humsavar()

        re_ft = r'(\w*)\s+([A-Z0-9]{6})\s+' + feature_id + \
                r'\s+p\.([A-Za-z]{3}\d+[A-Za-z]{3})\s+([A-Za-z]+)' +\
                r'\s+([\w\-]+)\s+(.*)'
        m = re.search(re_ft, humsavar_text)
        if not m:
            return None

        entry = {'main_gene_name': m.group(1),
                 'swiss_prot_ac': m.group(2),
                 'ft_id': feature_id,
                 'aa_change': m.group(3),
                 'type_of_variant': m.group(4),
                 'db_snp': m.group(5),
                 'disease_name': m.group(6)}
        return entry
