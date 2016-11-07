from nose.tools import eq_

from hope.domain.pdb import get_pdb_residue_start_position


def test_get_pdb_residue_start_position():
    pdb_content = "HEADER    TRANSFERASE                             07-NOV-11   3UJD\n" + \
    "TITLE     PHOSPHOETHANOLAMINE METHYLTRANSFERASE MUTANT (Y19F) FROM PLASMODIUM\n" + \
    "TITLE    2 FALCIPARUM IN COMPLEX WITH PHOSPHOCHOLINE\n" + \
    "ATOM      1  N   ASP A  10      33.398   8.728  21.636  1.00 33.06           N\n" + \
    "ANISOU    1  N   ASP A  10     4034   3993   4535    153   -130     14       N\n" + \
    "ATOM      2  CA  ASP A  10      31.997   9.135  21.559  1.00 31.90           C\n"
    start_pos = get_pdb_residue_start_position(pdb_content)
    eq_(start_pos, 10)
