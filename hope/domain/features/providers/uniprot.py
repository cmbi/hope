import logging
import re
import xml.etree.ElementTree as ET

from hope.domain.factory import make_contact_feature, make_range_feature, make_point_feature
from hope.models import AminoAcid
from hope.services.uniprot import humsavar, uniprot


_log = logging.getLogger(__name__)


VARP = re.compile(r"^([A-Z]) ?-> ?([A-Z\,]+)")
RANGEP = re.compile(r"^([0-9]+)\.\.([0-9]+)$")
POINTP = re.compile(r"^([0-9]+)$")

class UniprotFeatureProvider(object):

    @staticmethod
    def get_features(ac_code):
        _log.info("Getting features for '{}' from uniprot".format(ac_code))
        assert ac_code is not None

        text = uniprot.get_dataset_entry("uniprot", ac_code)
        lines = text.split('\n')

        features = []
        for i in range(len(lines)):
            if lines[i].startswith("FT "):
                if not lines[i][5].isspace():
                    ft_type = lines[i][5:21].strip()
                    ft_pos = lines[i][21:].strip()

                    ft_attrib = {}

                    j = i + 1
                    current_key = None
                    while lines[j].startswith("FT ") and lines[j][5].isspace():

                        content = lines[j][21:].strip()
                        if content.startswith("/"):
                            pi = content.find('=')
                            current_key = content[1: pi]
                            ft_attrib[current_key] = content[pi + 1:].strip()

                        elif current_key is not None:

                            ft_attrib[current_key] += content.strip()

                        j += 1

                    for key in ft_attrib:
                        ft_attrib[key] = ft_attrib[key].strip("\"")

                    feature = UniprotFeatureProvider._interpret_feature(ft_type, ft_pos, ft_attrib)
                    if feature is not None:
                        features.append(feature)
        return features

    @staticmethod
    def _interpret_feature(type_str, pos_str, attributes):
        _log.debug("Found {} feature at {}".format(type_str, pos_str))

        # Get Location
        #
        # The location is either a begin and end element, or a single
        # position element, with location as the parent.
        if RANGEP.match(pos_str):

            beg_str, end_str = pos_str.split('..')
            beg = int(beg_str)
            end = int(end_str)
            is_range_based = True

        elif POINTP.match(pos_str):

            pos = int(pos_str)
            is_range_based = False
        else:
            return None

        # Get optional values
        feature_id = attributes.get('id')
        note = attributes.get('note')
        evidence = attributes.get('evidence')
        if evidence is not None:
            refs = evidence.replace('|', ' ; ')
        else:
            refs = ''

        m = None
        original = None
        variation = None

        if note is not None:
            m = VARP.match(note)
        if m:
            original = m.group(1)
            variation = m.group(2)

        # Sequence variants can be parsed from humsavar; otherwise, create
        # the feature here.
        if type_str == 'VARIANT':
            if is_range_based:
                # Skip range based sequence variant features as humsavar
                # won't have a record of it.
                _log.debug("Skipping range feature. Won't be in humsavar")
                return None

            if feature_id is not None and feature_id[0:4] == 'VAR_':
                entry = humsavar.get_entry(feature_id)
                if entry is not None:
                    # DISEASE types have the name of the disease.
                    if entry['type_of_variant'].upper() == 'DISEASE':
                        desc = entry['disease_name']

                    feature = make_range_feature(
                        'EXPASY_VARIANT', 'uniprot', pos, pos)
                    feature['note'] = note
                    feature['variation'] = variation
                    feature['references'] = refs
                    feature['feature_id'] = feature_id
                    feature['mutant'] = AminoAcid.make_from_code(
                        entry['aa_change'][-3:])
                    feature['severity'] = entry['type_of_variant'].upper()
                    return feature

        if type_str == "MUTAGEN":
            if is_range_based:
                return None  # multi-residue mutagens aren't interesting

        if type_str == "DISULFID" and is_range_based:

            feature = make_contact_feature(type_str, 'uniprot', beg, end)

        elif is_range_based:

            feature = make_range_feature(type_str, 'uniprot', beg, end)
        else:
            feature = make_point_feature(type_str, 'uniprot', pos)

        if feature is not None:
            feature['note'] = note
            feature['variation'] = variation
            feature['references'] = refs
            feature['feature_id'] = feature_id

        return feature
