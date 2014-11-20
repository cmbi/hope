from namedlist import namedlist


__all__ = ['Feature', 'Report', 'Sequence']


Report = namedlist('Report', 'celery_ids position mutant sequences best_blast_pdb best_blast_su stills movies')
Sequence = namedlist('Sequence', 'accession_code residues source features')
Feature = namedlist('Feature', 'type_ class_ start end source note properties')
