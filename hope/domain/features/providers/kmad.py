import logging

from hope.domain.factory import make_point_feature, make_range_feature
from hope.services.kmad import kmad


_log = logging.getLogger(__name__)


class KmadFeatureProvider(object):
    @staticmethod
    def get_features(sequence, position, mutant_aa):
        _log.info("Getting features for sequence {} on position {}".format(
            sequence, position))
        assert sequence is not None
        assert position is not None
        assert mutant_aa is not None

        features = []
        features.extend(KmadFeatureProvider._get_ptms(
            sequence, position, mutant_aa))
        features.extend(KmadFeatureProvider._get_motifs(
            sequence, position, mutant_aa))

        _log.info("Got {} features from whatif".format(len(features)))
        return features

    @staticmethod
    def _get_motifs(sequence, position, mutant_aa):
        _log.info("Getting motifs")
        data = {
            'seq_data': sequence,
            'position': position,
            'mutant_aa': mutant_aa
        }
        residue = kmad.create('motifs', data)

        features = []
        for motif_id in residue['motifs']:
            motif = residue['motifs'][motif_id]
            feature = make_range_feature(
                'MOTIF', 'kmad', motif['start'], motif['end'])
            feature['name'] = motif_id
            feature['wild_status'] = motif['wild']
            feature['mutant_status'] = motif['mutant']
            feature['class'] = motif['class']
            feature['probability'] = motif['probability']
            features.append(feature)

        _log.info("Got {} motif features".format(len(features)))
        return features

    @staticmethod
    def _get_ptms(sequence, position, mutant_aa):
        _log.info("Getting PTMs")
        data = {
            'seq_data': sequence,
            'position': position,
            'mutant_aa': mutant_aa
        }
        residues = kmad.create('ptms', data)['residues']

        features = []
        for res in residues:
            for ptm_name in res['ptms']:
                feature = make_point_feature(
                    'PTM', 'kmad', res['position'])
                feature['name'] = ptm_name
                feature['wild_status'] = res['ptms'][ptm_name]['wild']
                feature['mutant_status'] = res['ptms'][ptm_name]['mutant']
                features.append(feature)

        _log.info("Got {} PTM features".format(len(features)))
        return features
