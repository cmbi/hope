import itertools
import logging
import xml.etree.ElementTree as ET
from collections import defaultdict

from hope.domain.factory import make_range_feature
from hope.domain.go_terms.providers.ebi import GoTermProvider
from hope.services.interpro import interpro
from hope.services.types import RecoverableServiceError

_log = logging.getLogger(__name__)


class InterproFeatureProvider(object):
    @staticmethod
    def get_features(sequence):
        _log.info("Getting features for sequence from interpro")

        interpro_xml = interpro.run(sequence)
        if len(interpro_xml) <= 0:
            raise RecoverableServiceError("empty response")

        root = ET.fromstring(interpro_xml)

        ns_map = {}
        if "software/unix/" in interpro_xml:
            ns_map["p"] = "https://ftp.ebi.ac.uk/pub/software/unix/iprscan/5/schemas"
        else:
            ns_map["p"] = "http://www.ebi.ac.uk/interpro/resources/schemas/interproscan5"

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
            go_term_provider = GoTermProvider()
            go_ac_codes = []
            go_terms = []
            for go_xref_elem in entry_elem.findall('p:go-xref',
                                                   namespaces=ns_map):
                go_id = go_xref_elem.get('id')
                go_ac_codes.append(go_id)
                term = go_term_provider.get_filtered_go_term(go_id)
                if term is not None:
                    go_terms.append(term)

            # Create one feature per domain residue range.
            for location_elem in match_elem.find('.//p:locations',
                                                 namespaces=ns_map):
                beg = int(location_elem.get('start'))
                end = int(location_elem.get('end'))
                feature = make_range_feature('INTERPRO', 'interpro', beg, end)
                if feature is not None:
                    feature['note'] = ipro_desc
                    feature['ac_code'] = ipro_ac_code
                    feature['go_ac_codes'] = go_ac_codes
                    feature['go_terms'] = go_terms
                    features.append(feature)
        features = InterproFeatureProvider._merge(features)

        _log.info("Got {} features from interpro".format(len(features)))
        return features

    @staticmethod
    def _merge(features):
        # Create dict where key = interpro ac_code and value is a list of
        # features with that accession code.
        f_dict = defaultdict(list)
        for f in features:
            f_dict[f['ac_code']].append(f)

        # Reduce each list so that features with overlapping ranges are merged
        # into a single feature; go_ids are also merged.
        reduced = []
        for ac_code, fs in list(f_dict.items()):
            # Sort fs by ascending start position. By sorting first, as soon as
            # a feature doesn't overlap the previous, it follows that all
            # previous features can be merged into one.
            fs = sorted(fs, key=lambda f: f['beg'])

            # Check if features overlap
            if len(fs) == 1:
                reduced.append(fs[0])
            else:
                pfs = []
                for i, f in enumerate(fs):
                    _log.debug("Iteration {}".format(i))
                    _log.debug([pf['ac_code'] for pf in pfs])

                    if len(pfs) == 0:
                        pfs.append(f)
                        continue

                    # If the current feature overlaps the previous, it can be
                    # merged with it; otherwise, merge all features in pfs.
                    pf = pfs[-1]
                    _log.debug("Prev: {}, {}".format(pf['beg'], pf['end']))
                    _log.debug("Curr: {}, {}".format(f['beg'], f['end']))
                    if f['beg'] >= pf['beg'] and f['beg'] <= pf['end'] or \
                       f['end'] <= pf['end'] and f['end'] <= pf['beg'] or \
                       f['beg'] == pf['end'] + 1:
                        mf = InterproFeatureProvider._merge_features(pf, f)
                        pfs.remove(pf)
                        pfs.append(mf)
                        continue
                    else:
                        pfs.append(f)
                reduced.extend(pfs)

        _log.info("Merged {} INTERPRO features into {}".format(
            len(features), len(reduced)))
        return reduced

    @staticmethod
    def _merge_features(f1, f2):
        _log.debug("Merging f1 ({},{}) with f2 ({}, {})".format(
            f1['beg'], f1['end'], f2['beg'], f2['end']))

        # Get the range of the merged feature
        rng_beg = min(f1['beg'], f2['beg'])
        rng_end = max(f1['end'], f2['end'])

        # Merge the go ids, ensuring there are no duplicates
        m_go_ac_codes = list(set(itertools.chain(f1['go_ac_codes'],
                                                 f2['go_ac_codes'])))
        m_go_terms = f1['go_terms']

        # Features are immutable, so create a new one with the
        # merged values.
        feature = make_range_feature('INTERPRO', 'interpro', rng_beg, rng_end)
        assert feature is not None
        feature['note'] = f1['note']
        feature['ac_code'] = f1['ac_code']
        feature['go_ac_codes'] = m_go_ac_codes
        feature['go_terms'] = m_go_terms

        _log.debug("Result: {}, {}".format(feature['beg'], feature['end']))
        return feature
