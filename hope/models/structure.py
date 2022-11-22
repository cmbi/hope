from enum import Enum

from hope.storage import storage
from hope.services.whatif import pdb_downloader


class ModelingMethod(Enum):
    ORIGINAL = 1
    ALPHAFOLD = 2


class StructureRepresentation:
    def __init__(self, chain):
        self.chain = chain

    def get_blast_id(self):
        raise TypeError("Not implemented")

    def get_content(self):
        raise TypeError("Not implemented")

    def get_source(self):
        raise TypeError("Not implemented")

    def get_sequence(self):
        raise TypeError("Not implemented")


class PdbStructureRepresentation(StructureRepresentation):
    def __init__(self, pdbid, chain):
        self.pdbid = pdbid
        StructureRepresentation.__init__(self, chain)

    def get_blast_id(self):
        return self.pdbid

    def get_content(self):
        return pdb_downloader.download(self.pdbid)

    def get_source(self):
        return 'pdb'

    def get_sequence(self):
        from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
        return WhatifSequenceProvider.get_sequence(self.pdbid, self.chain)

    def __repr__(self):
        return f"{self.pdbid} chain {self.chain}"


# made AF class
class AFStructureRepresentation(StructureRepresentation):
    def __init__(self, pdbid, chain):
        self.pdbid = pdbid
        StructureRepresentation.__init__(self, chain)

    def get_blast_id(self):
        return self.pdbid

    def get_content(self):
        return pdb_downloader.download(self.pdbid)

    def get_source(self):
        return 'alphafold-human'

    def get_sequence(self):
        from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
        return WhatifSequenceProvider.get_sequence(self.pdbid, self.chain)

    def __repr__(self):
        return f"{self.pdbid} chain {self.chain}"


class YasaraHomologyModelRepresentation(StructureRepresentation):
    def __init__(self, template_pdbid, local_path, whatif_id, chain):
        self.template_pdbid = template_pdbid
        self.local_path = local_path
        self.whatif_id = whatif_id
        StructureRepresentation.__init__(self, chain)

    def get_blast_id(self):
        return self.template_pdbid

    def get_content(self):
        with open(self.local_path, 'r') as f:
            return f.read()

    def get_source(self):
        return 'yasara'

    def get_sequence(self):
        from hope.domain.sequence.providers.whatif import WhatifSequenceProvider
        return WhatifSequenceProvider.get_sequence(self.whatif_id, self.chain)

    def __repr__(self):
        return f"{self.local_path} chain {self.chain}"
