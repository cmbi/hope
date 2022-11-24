import logging
import re
import xml.etree.ElementTree as ET

from hope.models import AminoAcid
from hope.services.vep import vep
from hope.domain.factory import make_point_feature


_log = logging.getLogger(__name__)

# ' Altered Coiled_coil (Pr = 0.10 | P = 0.04)'
QUOTED_PATTERN = re.compile(r"\(Pr \= (.*?) \| P \= (.*?)\)")


class VepFeatureProvider(object):

    @staticmethod
    def get_features(uniprot_ac: str, position: int, variant: str):

        features = []
        json_object = vep.get_for_variant(uniprot_ac, position, variant)

        mutpred2_score = json_object['MutPred2 score']
        feature = make_point_feature('MUTPRED2_SCORE', 'vep', position)
        feature['score'] = mutpred2_score
        feature['mutant'] = variant
        features.append(feature)

        mechanisms = json_object['Molecular mechanisms with Pr >= 0.01 and P < 0.05'].split(';')
        for mechanism in mechanisms:

            match = QUOTED_PATTERN.search(mechanism)
            if match is None:
                raise ValueError(f"No probability match in '{mechanism}'")

            probability = float(match.group(2))

            info = QUOTED_PATTERN.sub("", mechanism).strip()

            if len(info) > 0:
                feature = make_point_feature('MUTPRED2_MECHANISM', 'vep', position)
                feature['info'] = info
                feature['mutant'] = variant
                feature['probability'] = probability
                features.append(feature)

        motif_info = json_object['Motif information']

        feature = make_point_feature('MUTPRED2_MOTIF', 'vep', position)
        feature['info'] = motif_info
        features.append(feature)

        return features
