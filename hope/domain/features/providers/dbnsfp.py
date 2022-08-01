import logging
import re
import xml.etree.ElementTree as ET

from hope.models import AminoAcid
from hope.services.dbnsfp import dbnsfp
from hope.domain.factory import make_point_feature


_log = logging.getLogger(__name__)


VARP = re.compile(r"^([A-Z]) ?-> ?([A-Z\,]+)")
RANGEP = re.compile(r"^([0-9]+)\.\.([0-9]+)$")
POINTP = re.compile(r"^([0-9]+)$")

class DbnsfpFeatureProvider(object):

    @staticmethod
    def get_features(uniprot_ac_code):

        data = dbnsfp.get_data(uniprot_ac_code)

        features = []
        for record in data:

            position = int(record['amino_acid_position'])
            variant = record['alternative_amino_acid']
            revel_score = float(record['revel'])
            enst_id = record['ensemble_transcript_id']

            feature = make_point_feature('REVEL_SCORE', 'uniprot', position)
            feature['note'] = str(enst_id)
            feature['score'] = revel_score
            feature['mutant'] = variant

            features.append(feature)

        return features
