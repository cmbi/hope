from typing import Optional
import os
import requests

from hope.domain.factory import make_point_feature


class EveFeatureProvider:

    vcf_path = None

    @staticmethod
    def get_features(uniprot_ac: str):
        r = requests.get(f"https://rest.uniprot.org/uniprotkb/{uniprot_ac}.txt")
        if r.status_code != 200:
            return []

        id_ = None
        for line in r.text.split('\n'):
            if line.startswith("ID "):
                id_ = line.split()[1]
                break
        else:
            return []

        vcf_path = os.path.join(EveFeatureProvider.vcf_path, f"{id_}.vcf")
        if not os.path.isfile(vcf_path):
            return []

        features = []
        with open(vcf_path, 'rt') as f:
            for line in f:
                if line.startswith("#"):
                    continue

                row = line.split('\t')

                info = {}
                for expr in row[-1].split(';'):
                    key, value = expr.split('=')
                    info[key] = value

                eve_score = float(info['EVE'])
                protein_mutant = info['ProtMut']

                ac, swap = protein_mutant.split('_')

                wt = swap[0]
                mut = swap[-1]
                pos = int(swap[1: -1])

                feature = make_point_feature("EVE_VARIANT", "eve", pos)
                feature['amino_acid_change'] = swap
                feature['mutant'] = mut
                feature['score'] = eve_score
                feature['reference'] = f"https://evemodel.org/proteins/{id_}"
                feature['eve_id'] = id_

                features.append(feature)

        return features
