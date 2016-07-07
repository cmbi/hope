from hope.domain.models import get_aa_for_letter

class Job(object):
    def __init__(self, sequence, position, mutant):
        if position < 1 or position > len(sequence) + 1:
            raise ValueError("Position {} outside sequence range 1-{}".format(
                position, len(sequence) + 1))

        self._sequences = {}
        self._sequences['user'] = sequence
        self._position = position
        self._mutant = get_aa_for_letter(mutant)
        self._wildtype = get_aa_for_letter(sequence[position + 1])
        self._blast_hits = {'pdb': None, 'swissprot': None}

    @property
    def wildtype(self):
        return self._wildtype

    @property
    def mutant(self):
        return self._mutant

    @property
    def position(self):
        return self._position

    def set_blast_hit(self, databank, blast_hit):
        if databank not in self._blast_hits.keys():
            raise ValueError("Unexpected BLAST databank '{}'".format(databank))
        self._blast_hits[databank] = blast_hit

    def get_blast_hit(self, databank):
        if databank not in self._blast_hits.keys():
            raise ValueError("Unexpected BLAST databank '{}'".format(databank))
        return self._blast_hits[databank]

    def add_sequence(self, sequence):
        source = sequence.get_source()
        if source in self._sequences.keys():
            raise ValueError("{} sequence already exists".format(source))
        self._sequences[source] = sequence
        return sequence


class Sequence(object):
    def __init__(self, accession_code, source, residues):
        self._accession_code = accession_code
        self._source = source
        self._residues = residues
        self._features = []

    def add_feature(self, feature):
        self._features.append(feature)


class Feature(object):
    def __init__(self):
        pass

class PointFeature(object):
    pass

class RangeFeature(object):
    pass

class ContactFeature(object):
    pass
