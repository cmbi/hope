class Residue(object):
    def __init__(self, amino_acid, position):
        self._amino_acid = amino_acid
        self._position = position

    @property
    def amino_acid(self):
        return self._amino_acid

    @property
    def position(self):
        return self._position
