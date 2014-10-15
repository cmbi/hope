from collections import namedtuple


__all__ = ['make_raw_feature']


RawFeature = namedtuple('RawFeature', ['type_',
                                       'start',
                                       'end',
                                       'mutant',
                                       'note',
                                       'score',
                                       'bool_',  # TODO: What is this really?
                                       'severity',
                                       'feature_id',
                                       'document_id',
                                       'source'])


def make_raw_feature(type_, start, end, mutant=None, note=None, score=0.0,
                     bool_=None, severity=None, feature_id=None,
                     document_id=None, source=None):
    return RawFeature(type_, start, end, mutant, note, score, bool_, severity,
                      feature_id, document_id, source)
