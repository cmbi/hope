import os

from nose.tools import eq_

from hope.domain.features.providers.xssp import HsspFeatureProvider


def test_parse():
    test_data = """
        # STOCKHOLM 1.0
        #=GF CC DATE   2014-06-16
        #=GF CC PDBID  4GPL
        #=GF CC HEADER LIGASE/LIGASE INHIBITOR                 21-AUG-12   4GPL
        #=GF CC COMPND MOL_ID: 1; MOLECULE: ACE-PTR-THR-PRO-GLU-PRO, PEPTIDE INHIBITOR; CHAIN
        #=GF CC SOURCE MOL_ID: 1; SYNTHETIC: YES; MOL_ID: 2; ORGANISM_SCIENTIFIC: HOMO SAPIEN
        #=GF CC AUTHOR G.BORGSTAHL,A.NATARAJAN
        #=GF CC DBREF  4GPL B   47   351  UNP    P22681   CBL_HUMAN       47    351
        #=GF CC DBREF  4GPL A    6    12  PDB    4GPL     4GPL             6     12
        #=GF CC PDB file contains 2 chains. Used chain is B
        #=GF ID 4GPL/B
        #=GF SQ 259
        #=GF CC ## RESIDUE INFORMATION
        #=GF CC SeqNo   PDBNo AA STRUCTURE BP1 BP2  ACC  NOCC VAR
        #=GF RI     1    47 B P              0   0  122    61   7
        #=GF RI     2    48 B P        -     0   0   17   168  72
        #=GF CC ## SEQUENCE PROFILE AND ENTROPY
        #=GF CC   SeqNo PDBNo   V   L   I   M   F   W   Y   G   A   P   S   T   C   H   R   K   Q   E   N   D  NOCC NDEL NINS ENTROPY RELENT WEIGHT
        #=GF PR     1    47 B   0   0   0   0   0   0   0   0   2  97   2   0   0   0   0   0   0   0   0   0    61    0    0   0.167      5  0.93
        #=GF PR     2    48 B   0   1   0   0   0   0   0   0   0  36   2   0   0   0   6  11  42   0   1   1   168    0    0   1.364     45  0.28
        #=GF PR     3    49 B   1   8   1   1   4   0   0  24  44   5   1   5   2   0   1   0   1   0   1   0   168    0    0   1.750     58  0.21
        """
    features = HsspFeatureProvider._parse(test_data)
    eq_(len(features), 25)


def test_parse_2rhw():
    tests_dir = os.path.dirname(os.path.realpath(__file__))
    test_data_path = os.path.join(tests_dir, 'data', '2rhw.hssp')
    with open(test_data_path, 'r') as f:
        test_data = f.read()
    features = HsspFeatureProvider._parse(test_data)
    eq_(len(features), 1336)


def test_parse_p68091():
    tests_dir = os.path.dirname(os.path.realpath(__file__))
    test_data_path = os.path.join(tests_dir, 'data', 'p68091.hssp')
    with open(test_data_path, 'r') as f:
        test_data = f.read()
    features = HsspFeatureProvider._parse(test_data)
    eq_(len(features), 1084)

    features = [f for f in features if f['position'] == 281]

    eq_(len(features), 5)
    eq_(features[0]['position'], 281)
    eq_(features[1]['position'], 281)
    eq_(features[2]['position'], 281)
    eq_(features[3]['position'], 281)
    eq_(features[4]['position'], 281)
    eq_(features[0]['score'], 1.0)
    eq_(features[1]['score'], 1.0)
    eq_(features[2]['score'], 96.0)
    eq_(features[3]['score'], 2.0)
    eq_(features[4]['score'], 1.0)


def test_parse_p61764():
    tests_dir = os.path.dirname(os.path.realpath(__file__))
    test_data_path = os.path.join(tests_dir, 'data', 'p61764.hssp')
    with open(test_data_path, 'r') as f:
        test_data = f.read()
    features = HsspFeatureProvider._parse(test_data)
    eq_(len(features), 2392)
