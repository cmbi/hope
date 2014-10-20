from collections import namedtuple


__all__ = ['Feature']


Feature = namedtuple('Feature', [
    'type_', 'class_', 'start', 'end', 'source', 'note', 'properties'
])
