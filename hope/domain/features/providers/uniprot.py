import logging
import re
import xml.etree.ElementTree as ET

from hope.domain.features.types import make_raw_feature
from hope.services.uniprot import get_dataset_entry


_log = logging.getLogger(__name__)


class UniprotFeatureProvider(object):
    def get_features(self, ac_code):
        _log.info("Getting features for '{}' from uniprot".format(ac_code))
        assert ac_code is not None

        # UpperCase the name to prevent duplicate retrieval
        # TODO: Should this be done here?
        ac_code = ac_code.upper()

        ns_map = {'u': 'http://uniprot.org/uniprot'}
        uniprot_xml = get_dataset_entry('uniprot', ac_code)
        root = ET.fromstring(uniprot_xml)

        # Get references
        references = {}
        for ref_elem in root.findall('./u:entry/u:reference',
                                     namespaces=ns_map):
            key = ref_elem.get('key')
            # Iterate over the references, setting doi to the correct value
            # for the type. The order of the types are in ascending priority
            # order; that is, DOI beats PUBMED beats MEDLINE.
            for db_ref_elem in ref_elem('./u:citation/u:dbReference',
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
            references[key] = doi

        # Create features
        features = []
        for feature_elem in root.findall('./u:entry/u:feature',
                                         namespaces=ns_map):
            # Get type
            type_ = re.sub(r'\W', '_', feature_elem.get('type').upper())

            # Get Location
            #
            # The location is either a begin and end element, or a single
            # position element, with location as the parent.
            #
            # TODO: Don't use asserts. Check it and raise an error because the
            #       xml doesn't confirm to the xsd.
            location_elem = feature_elem.find('u:location', namespaces=ns_map)
            assert location_elem is not None
            position_elem = location_elem.find('u:position', namespaces=ns_map)
            if position_elem:
                beg = int(position_elem.get('position'))
                end = beg
            else:
                beg_elem = location_elem.find('u:begin', namespace=ns_map)
                end_elem = location_elem.find('u:end', namespace=ns_map)
                assert beg_elem is not None and end_elem is not None
                beg = int(beg_elem.get('position'))
                end = int(end_elem.get('position'))

            # Get optional values
            feature_id = feature_elem.get('id')
            desc = feature_elem.get('description')
            variation = feature_elem.findtext('variation', namespace=ns_map)

            # Add sequence variant
            # TODO: Check this block. handle called twice and continue used.
            #       Maybe it can be refactored.
            # TODO: Can handle_variant_range return features and not take the
            #       param?
            # TODO: Factor out this nasty if statement (perhaps a factory?)
            has_expasy = False
            if type_ == 'SEQUENCE_VARIANT':
                if feature_id is not None and feature_id[0:3] == 'VAR_':
                    has_expasy = True
                    if position_elem is None:
                        self._handle_variant_range(features, type_, beg, end,
                                                   variation, feature_id,
                                                   None, desc, None)
                    continue
                self._handle_variant_range(features, type_, beg, end,
                                           variation, feature_id, None, desc,
                                           None)
                continue
            elif type_ == 'SPLICE_VARIANT':
                if feature_id is not None and feature_id[0:3] == 'VSP_':
                    raw_feature = make_raw_feature(type_, beg, end,
                                                   bool_=True,
                                                   feature_id=feature_id,
                                                   note=desc)
                    features.append(raw_feature)
                    continue
            elif type_ == 'SEQUENCE_CONFLICT':
                # Handle multiple references by getting each DOI and
                # separating them with ';'
                refs = ' ; '.join(feature_elem.get('ref', '').split(' '))
                self._handle_variant_range(features, type_, beg, end,
                                           variation, None, refs, desc, None)
                continue
            elif type_ == 'MUTAGENESIS_SITE':
                self._handle_variant_range(features, type_, beg, end,
                                           variation, None, None, desc, None)
                continue
            else:
                raw_feature = make_raw_feature(type_, beg, end,
                                               feature_id=feature_id,
                                               note=desc)
                features.append(raw_feature)

        # Parse and add ExPASy features once here
        if (has_expasy):
            features.extend(self._parse_humsavar_for_ac(ac_code))

        return features

    def _handle_variant_range(self):
        pass

    def _parse_humsavar_for_ac(self, ac_code):
        pass
