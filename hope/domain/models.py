from collections import OrderedDict
from namedlist import namedlist, NO_DEFAULT


__all__ = ['Feature', 'Report', 'Sequence']


Report = namedlist(
    'Report',
    OrderedDict((
        ('position', NO_DEFAULT),
        ('mutant', NO_DEFAULT),
        ('sequences', NO_DEFAULT),
        ('best_blast_pdb', None),
        ('best_blast_su', None),
        ('stills', []),
        ('movies', []),
        ('tasks', [
            {"name": "blast_pdb", "id": None},
            {"name": "blast_swissprot_uniprot", "id": None},
            {"name": "gather_das_data", "id": None},
            {"name": "gather_esp_data", "id": None},
            {"name": "gather_interpro_data", "id": None},
            {"name": "gather_pisa_data", "id": None},
            {"name": "gather_structure_model_data", "id": None},
            {"name": "gather_uniprot_data", "id": None},
            {"name": "gather_hssp_data", "id": None},
            {"name": "create_stills", "id": None},
            {"name": "create_movies", "id": None}]),)))
Sequence = namedlist('Sequence', 'accession_code residues source features')
Feature = namedlist('Feature', 'type_ class_ start end source note properties')
