import logging
import re
import xml.etree.ElementTree as ET

from hope.models import AminoAcid
from hope.services.dbnsfp import dbnsfp
from hope.domain.factory import make_point_feature


_log = logging.getLogger(__name__)


class DbnsfpFeatureProvider(object):

    @staticmethod
    def get_features(uniprot_ac: str):

        features = []

        # META RNN
        records = dbnsfp.get_metarnn_records_for(uniprot_ac)
        for record in records:

            aapos = record['aapos']
            score = record['score']
            aaalt = record['aaalt']

            feature = make_point_feature('METARNN_SCORE', 'dbnsfp', aapos)
            feature['score'] = score
            feature['mutant'] = aaalt

            features.append(feature)

        return features
