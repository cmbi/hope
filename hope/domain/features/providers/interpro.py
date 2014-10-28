import logging
import xml.etree.ElementTree as ET
from collections import defaultdict

from hope.domain.features.factory import make_feature
from hope.services.interpro import interpro


_log = logging.getLogger(__name__)


class InterproFeatureProvider(object):
    def get_features(self, sequence):
        _log.info("Getting features for sequence from interpro")

        ns_map = {
            'p': 'http://www.ebi.ac.uk/interpro/resources/schemas/interproscan5'
        }
        interpro_xml = interpro.run(sequence)

        # TODO: interpro_xml can contain error information if it didn't run
        # properly. Parse this an raise an error. Does this belong in the
        # service module?

        root = ET.fromstring(interpro_xml)

        # Create features
        features = []
        for match_elem in root.find('./p:protein/p:matches',
                                    namespaces=ns_map):
            entry_elem = match_elem.find('.//p:signature/p:entry',
                                         namespaces=ns_map)
            if entry_elem is None:
                _log.debug("Skipping unintegrated match")
                continue

            # Parse feature data
            ipro_ac_code = entry_elem.get("ac")
            ipro_desc = entry_elem.get("desc")

            # Parse go data
            go_ac_codes = []
            for go_xref_elem in entry_elem.findall('p:go-xref',
                                                   namespaces=ns_map):
                go_ac_codes.append(go_xref_elem.get('id'))

            # Create one feature per domain residue range.
            for location_elem in match_elem.find('.//p:locations',
                                                 namespaces=ns_map):
                beg = int(location_elem.get('start'))
                end = int(location_elem.get('end'))
                feature = make_feature('INTERPRO', beg, end, 'interpro',
                                       ipro_desc, properties={
                                           'ac_code': ipro_ac_code,
                                           'go_ac_codes': go_ac_codes,
                                       })
                if feature is not None:
                    features.append(feature)

        features = self._merge(features)

        _log.info("Got {} features from interpro".format(len(features)))
        return features

    def _merge(self, features):
        # Create dict where key = interpro ac_code and value is a list of
        # features with that accession code.
        f_dict = defaultdict(list)
        for f in features:
            f_dict[f.properties['ac_code']].append(f)

        # Reduce each list so that features with overlapping ranges are merged
        # into a single feature; go_ids are also merged.
        reduced = []
        for ac_code, fs in f_dict.iteritems():
            # Sort fs by ascending start position. By sorting first, as soon as
            # a feature doesn't overlap the previous, it follows that all
            # previous features can be merged into one.
            fs = sorted(fs, cmp=lambda f1, f2: cmp(f1.start, f2.start))

            # Check if features overlap
            pfs = []
            for f in fs:
                if len(pfs) == 0:
                    pfs.append(f)
                    continue

                # If the current feature overlaps the previous, it can be merged
                # with it; otherwise, merge all features in pfs.
                pf = pfs[-1]
                if f.start >= pf.start and f.start <= pf.end or \
                   f.end <= pf.end and f.beg <= pf.end:
                    pfs.append(f)
                    continue
                else:
                    # Get the range of the merged feature
                    rng_beg = min([a.start for a in pfs])
                    rng_end = max([a.end for a in pfs])

                    # Merge the go ids, ensuring there are no duplicates
                    go_ac_codes = []
                    for pf in pfs:
                        for go_ac_code in pf.properties['go_ac_codes']:
                            if go_ac_code not in go_ac_codes:
                                go_ac_codes.append(go_ac_code)

                    # Features are immutable, so create a new one with the
                    # merged values.
                    feature = make_feature(
                        'INTERPRO', rng_beg, rng_end, 'interpro', pfs[0].note,
                        properties={
                            'ac_code': pfs[0].properties['ac_code'],
                            'go_ac_codes': go_ac_codes})
                    assert feature is not None
                    reduced.append(feature)

                    # Clear the previous values apart from the current one,
                    # which serves as the first value for the the next merging.
                    pfs = [f]
        return reduced
