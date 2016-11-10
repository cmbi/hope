import logging

from hope.domain.factory import make_point_feature, make_range_feature
from hope.services.kmad import kmad


_log = logging.getLogger(__name__)


class KmadFeatureProvider(object):
    @staticmethod
    def get_features(sequence, position, mutation):
        _log.info("Getting features for sequence {} on position {}".format(
            sequence, position))
        assert all([sequence, position, mutation])

        features = []
        features.extend(KmadFeatureProvider._get_ptms(
            sequence, position, mutation))
        features.extend(KmadFeatureProvider._get_motifs(
            sequence, position, mutation))
        features.extend(KmadFeatureProvider._get_disorder_features(sequence))

        _log.info("Got {} features from KMAD".format(len(features)))
        return features

    @staticmethod
    def _get_disorder_features(sequence):
        _log.info("Getting disorder features for sequence {}".format(sequence))
        assert sequence is not None

        features = []
        prediction = KmadFeatureProvider._get_disorder_prediction(sequence)
        for i, res in enumerate(prediction):
            #  0 means the ith residue is structured
            if res != 0:
                feature = make_point_feature('DISORDER', 'kmad', i + 1)
                #  possible disorder levels are 1 and 2: 1 is somewhere between
                #  structured and unstructured, and 2 is very likely tpo be
                #  disordered
                feature['level'] = res
                features.append(feature)

        _log.info("Got {} features from KMAD".format(len(features)))
        return features

    @staticmethod
    def _get_disorder_prediction(sequence):
        prediction = KmadFeatureProvider._get_d2p2_prediction(sequence)
        if prediction:
            _log.info("Got disorder prediction from D2P2")
            return prediction
        else:
            _log.info("Getting disorder prediction from other methods")
            prediction = KmadFeatureProvider._get_consensus_prediction(sequence)
            return prediction

    @staticmethod
    def _get_d2p2_prediction(sequence):
        data = {
            'seq_data': sequence,
            'prediction_methods': 'd2p2'
        }
        result = kmad.create('predict', data)
        if (result and 'prediction' in list(result.keys()) and
                'd2p2' in list(result['prediction'].keys())):
            return result['prediction']['d2p2']
        else:
            return None

    @staticmethod
    def _get_consensus_prediction(sequence):
        prediction_methods = ['iupred', 'disopred']
        data = {
            'seq_data': sequence,
            'prediction_methods': ' '.join(prediction_methods)
        }
        prediction = kmad.create('predict', data)['prediction']
        return prediction['consensus']

    @staticmethod
    def _get_motifs(sequence, position, mutation):
        _log.info("Getting motifs")
        data = {
            'seq_data': sequence,
            'position': position,
            'mutant_aa': mutation
        }
        residue = kmad.create('motifs', data)

        features = []
        for motif_id in residue['motifs']:
            motif = residue['motifs'][motif_id]
            feature = make_range_feature(
                'SLIM', 'kmad', motif['start'], motif['end'])
            feature['name'] = motif_id
            feature['wild_status'] = motif['wild']
            feature['mutant_status'] = motif['mutant']
            feature['class'] = motif['class']
            feature['probability'] = motif['probability']
            features.append(feature)

        _log.info("Got {} motif features".format(len(features)))
        return features

    @staticmethod
    def _get_ptms(sequence, position, mutation):
        _log.info("Getting PTMs")
        data = {
            'seq_data': sequence,
            'position': position,
            'mutant_aa': mutation
        }
        residues = kmad.create('ptms', data)['residues']

        features = []
        for res in residues:
            for ptm_name in res['ptms']:
                feature = make_point_feature(
                    'PTM', 'kmad', res['position'])
                ptm = res['ptms'][ptm_name]
                feature['name'] = ptm_name
                feature['wild_status'] = ptm['wild']
                feature['mutant_status'] = ptm['mutant']
                if 'info' in list(ptm.keys()):
                    feature['description'] = ptm['info']
                else:
                    feature['description'] = ""
                features.append(feature)

        _log.info("Got {} PTM features".format(len(features)))
        return features
