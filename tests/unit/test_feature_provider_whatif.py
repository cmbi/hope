from mock import patch
from nose.tools import eq_, with_setup

from hope.domain.features.providers.whatif import WhatifFeatureProvider
from hope.services.helpers.cache import cache_manager as cm


def setup():
    cm.load_config({
        'redis': {'redis.backend': 'dogpile.cache.null'}
    })


def teardown():
    cm.reset()


@patch('hope.domain.features.providers.whatif.whatif')
@with_setup(setup, teardown)
def test_get_residue_dssp(mock_whatif):
    test_data = [
        {'residue': {
            'number': 1, 'type': 'THR', 'model_number': 0, 'chain': 'A'},
         'value': 'C'},
        {'residue': {
            'number': 2, 'type': 'THR', 'model_number': 0, 'chain': 'A'},
         'value': 'S'},
        {'residue': {
            'number': 3, 'type': 'CYS', 'model_number': 0, 'chain': 'A'},
         'value': 'S'},
        {'residue': {
            'number': 4, 'type': 'CYS', 'model_number': 0, 'chain': 'A'},
         'value': 'C'},
        {'residue': {
            'number': 5, 'type': 'PRO', 'model_number': 0, 'chain': 'A'},
         'value': 'C'},
        {'residue': {
            'number': 6, 'type': 'SER', 'model_number': 0, 'chain': 'A'},
         'value': 'C'},
        {'residue': {
            'number': 7, 'type': 'ILE', 'model_number': 0, 'chain': 'A'},
         'value': 'H'},
        {'residue': {
            'number': 8, 'type': 'VAL', 'model_number': 0, 'chain': 'A'},
         'value': 'H'},
        {'residue': {
            'number': 9, 'type': 'ALA', 'model_number': 0, 'chain': 'A'},
         'value': 'H'},
        {'residue': {
            'number': 10, 'type': 'ARG', 'model_number': 0, 'chain': 'A'},
         'value': 'H'},
    ]
    mock_whatif.call.return_value = test_data

    features = WhatifFeatureProvider._get_residue_dssp('1crn')
    eq_(len(features), 4)
    eq_(features[0]['type_'], 'TURN')
    eq_(features[0]['beg'], 1)
    eq_(features[0]['end'], 1)
    eq_(features[1]['type_'], 'STRAND')
    eq_(features[1]['beg'], 2)
    eq_(features[1]['end'], 3)
    eq_(features[2]['type_'], 'TURN')
    eq_(features[2]['beg'], 4)
    eq_(features[2]['end'], 6)
    eq_(features[3]['type_'], 'HELIX')
    eq_(features[3]['beg'], 7)
    eq_(features[3]['end'], 10)


@patch('hope.domain.features.providers.whatif.whatif')
@with_setup(setup, teardown)
def test_get_cysteine_metal(mock_whatif):
    test_data = [
        {'cysteine': [{'pdb_number': 1081, 'chain': 'A', 'insertion_code': None,
                       'number': 130, 'model_number': 0, 'type': 'CYS'},
                      {'pdb_number': 2162, 'chain': 'A', 'insertion_code': None,
                       'number': 419, 'model_number': 0, 'type': 'ZN'}]},
        {'cysteine': [{'pdb_number': 1089, 'chain': 'A', 'insertion_code': None,
                       'number': 138, 'model_number': 0, 'type': 'CYS'},
                      {'pdb_number': 2162, 'chain': 'A', 'insertion_code': None,
                       'number': 419, 'model_number': 0, 'type': 'ZN'}]},
        {'cysteine': [{'pdb_number': 1092, 'chain': 'A', 'insertion_code': None,
                       'number': 141, 'model_number': 0, 'type': 'CYS'},
                      {'pdb_number': 2162, 'chain': 'A', 'insertion_code': None,
                       'number': 419, 'model_number': 0, 'type': 'ZN'}]},
        {'cysteine': [{'pdb_number': 1081, 'chain': 'B', 'insertion_code': None,
                       'number': 338, 'model_number': 0, 'type': 'CYS'},
                      {'pdb_number': 2162, 'chain': 'B', 'insertion_code': None,
                       'number': 424, 'model_number': 0, 'type': 'ZN'}]},
        {'cysteine': [{'pdb_number': 1089, 'chain': 'B', 'insertion_code': None,
                       'number': 346, 'model_number': 0, 'type': 'CYS'},
                      {'pdb_number': 2162, 'chain': 'B', 'insertion_code': None,
                       'number': 424, 'model_number': 0, 'type': 'ZN'}]},
        {'cysteine': [{'pdb_number': 1092, 'chain': 'B', 'insertion_code': None,
                       'number': 349, 'model_number': 0, 'type': 'CYS'},
                      {'pdb_number': 2162, 'chain': 'B', 'insertion_code': None,
                       'number': 424, 'model_number': 0, 'type': 'ZN'}]}]
    mock_whatif.call.return_value = test_data

    features = WhatifFeatureProvider._get_cysteine_metal('4BUE')
    eq_(len(features), 6)


@patch('hope.domain.features.providers.whatif.whatif')
@with_setup(setup, teardown)
def test_get_torsion_angles(mock_whatif):
    test_data = [
        {'angles': {'omega': 178.8762, 'phi': 999.9, 'psi': 147.66},
         'residue': {'chain': 'A', 'number': 1, 'type': 'THR',
                     'model_number': 0}},
        {'angles': {'omega': -179.4525, 'phi': -107.8325, 'psi': 144.3462},
         'residue': {'chain': 'A', 'number': 2, 'type': 'THR',
                     'model_number': 0}},
        {'angles': {'omega': -177.9395, 'phi': -131.1704, 'psi': 133.2912},
         'residue': {'chain': 'A', 'number': 3, 'type': 'CYS',
                     'model_number': 0}},
        {'angles': {'omega': -176.8526, 'phi': -118.8966, 'psi': 151.2027},
         'residue': {'chain': 'A', 'number': 4, 'type': 'CYS',
                     'model_number': 0}},
        {'angles': {'omega': -179.4075, 'phi': -76.1815, 'psi': -18.9794},
         'residue': {'chain': 'A', 'number': 5, 'type': 'PRO',
                     'model_number': 0}},
        {'angles': {'omega': 177.5502, 'phi': -157.9243, 'psi': 166.0272},
         'residue': {'chain': 'A', 'number': 6, 'type': 'SER',
                     'model_number': 0}},
        {'angles': {'omega': 178.2776, 'phi': -63.5795, 'psi': -42.1007},
         'residue': {'chain': 'A', 'number': 7, 'type': 'ILE',
                     'model_number': 0}},
        {'angles': {'omega': -178.4171, 'phi': -55.9303, 'psi': -44.5613},
         'residue': {'chain': 'A', 'number': 8, 'type': 'VAL',
                     'model_number': 0}},
        {'angles': {'omega': 178.0756, 'phi': -61.3649, 'psi': -43.7791},
         'residue': {'chain': 'A', 'number': 9, 'type': 'ALA',
                     'model_number': 0}},
        {'angles': {'omega': -179.8062, 'phi': -63.1934, 'psi': -43.3035},
         'residue': {'chain': 'A', 'number': 10, 'type': 'ARG',
                     'model_number': 0}},
        {'angles': {'omega': 179.823, 'phi': -61.2088, 'psi': -42.4304},
         'residue': {'chain': 'A', 'number': 11, 'type': 'SER',
                     'model_number': 0}},
        {'angles': {'omega': 177.2821, 'phi': -64.9204, 'psi': -39.4895},
         'residue': {'chain': 'A', 'number': 12, 'type': 'ASN',
                     'model_number': 0}},
        {'angles': {'omega': -177.8988, 'phi': -59.1024, 'psi': -47.212},
         'residue': {'chain': 'A', 'number': 13, 'type': 'PHE',
                     'model_number': 0}},
        {'angles': {'omega': 177.3232, 'phi': -62.8233, 'psi': -35.2318},
         'residue': {'chain': 'A', 'number': 14, 'type': 'ASN',
                     'model_number': 0}},
        {'angles': {'omega': 179.4876, 'phi': -69.2397, 'psi': -41.2188},
         'residue': {'chain': 'A', 'number': 15, 'type': 'VAL',
                     'model_number': 0}},
        {'angles': {'omega': -178.6802, 'phi': -56.6716, 'psi': -36.0008},
         'residue': {'chain': 'A', 'number': 16, 'type': 'CYS',
                     'model_number': 0}},
        {'angles': {'omega': -176.7046, 'phi': -77.0685, 'psi': -16.1267},
         'residue': {'chain': 'A', 'number': 17, 'type': 'ARG',
                     'model_number': 0}},
        {'angles': {'omega': 179.8916, 'phi': -53.2088, 'psi': -46.1677},
         'residue': {'chain': 'A', 'number': 18, 'type': 'LEU',
                     'model_number': 0}},
        {'angles': {'omega': -179.8797, 'phi': -77.1897, 'psi': -7.5978},
         'residue': {'chain': 'A', 'number': 19, 'type': 'PRO',
                     'model_number': 0}},
        {'angles': {'omega': -179.1004, 'phi': 106.2572, 'psi': 7.3118},
         'residue': {'chain': 'A', 'number': 20, 'type': 'GLY',
                     'model_number': 0}},
        {'angles': {'omega': 178.2308, 'phi': -52.6747, 'psi': 136.3442},
         'residue': {'chain': 'A', 'number': 21, 'type': 'THR',
                     'model_number': 0}},
        {'angles': {'omega': 177.3166, 'phi': -56.9772, 'psi': 146.6175},
         'residue': {'chain': 'A', 'number': 22, 'type': 'PRO',
                     'model_number': 0}},
        {'angles': {'omega': -175.8089, 'phi': -56.4129, 'psi': -36.1918},
         'residue': {'chain': 'A', 'number': 23, 'type': 'GLU',
                     'model_number': 0}},
        {'angles': {'omega': 179.0117, 'phi': -63.4304, 'psi': -34.8606},
         'residue': {'chain': 'A', 'number': 24, 'type': 'ALA',
                     'model_number': 0}},
        {'angles': {'omega': 175.9646, 'phi': -74.7667, 'psi': -37.8945},
         'residue': {'chain': 'A', 'number': 25, 'type': 'ILE',
                     'model_number': 0}},
        {'angles': {'omega': 178.5629, 'phi': -64.948, 'psi': -31.6862},
         'residue': {'chain': 'A', 'number': 26, 'type': 'CYS',
                     'model_number': 0}},
        {'angles': {'omega': -178.802, 'phi': -62.0362, 'psi': -54.0318},
         'residue': {'chain': 'A', 'number': 27, 'type': 'ALA',
                     'model_number': 0}},
        {'angles': {'omega': 177.2871, 'phi': -68.7783, 'psi': -25.4865},
         'residue': {'chain': 'A', 'number': 28, 'type': 'THR',
                     'model_number': 0}},
        {'angles': {'omega': -171.8006, 'phi': -67.5929, 'psi': -36.3002},
         'residue': {'chain': 'A', 'number': 29, 'type': 'TYR',
                     'model_number': 0}},
        {'angles': {'omega': -171.5965, 'phi': -108.9568, 'psi': -18.4731},
         'residue': {'chain': 'A', 'number': 30, 'type': 'THR',
                     'model_number': 0}},
        {'angles': {'omega': 171.4962, 'phi': 91.8159, 'psi': -3.0677},
         'residue': {'chain': 'A', 'number': 31, 'type': 'GLY',
                     'model_number': 0}},
        {'angles': {'omega': -178.0767, 'phi': -69.5154, 'psi': 164.3756},
         'residue': {'chain': 'A', 'number': 32, 'type': 'CYS',
                     'model_number': 0}},
        {'angles': {'omega': 174.8246, 'phi': -129.7616, 'psi': 157.0327},
         'residue': {'chain': 'A', 'number': 33, 'type': 'ILE',
                     'model_number': 0}},
        {'angles': {'omega': 176.2962, 'phi': -111.5632, 'psi': 129.5884},
         'residue': {'chain': 'A', 'number': 34, 'type': 'ILE',
                     'model_number': 0}},
        {'angles': {'omega': -179.0296, 'phi': -124.1306, 'psi': 158.1273},
         'residue': {'chain': 'A', 'number': 35, 'type': 'ILE',
                     'model_number': 0}},
        {'angles': {'omega': -177.7448, 'phi': -78.1508, 'psi': -24.3519},
         'residue': {'chain': 'A', 'number': 36, 'type': 'PRO',
                     'model_number': 0}},
        {'angles': {'omega': -176.3953, 'phi': -89.7397, 'psi': -161.7112},
         'residue': {'chain': 'A', 'number': 37, 'type': 'GLY',
                     'model_number': 0}},
        {'angles': {'omega': -174.6984, 'phi': -120.8065, 'psi': 1.2391},
         'residue': {'chain': 'A', 'number': 38, 'type': 'ALA',
                     'model_number': 0}},
        {'angles': {'omega': -178.5625, 'phi': -114.626, 'psi': 104.5119},
         'residue': {'chain': 'A', 'number': 39, 'type': 'THR',
                     'model_number': 0}},
        {'angles': {'omega': 176.7376, 'phi': -75.5251, 'psi': 145.3568},
         'residue': {'chain': 'A', 'number': 40, 'type': 'CYS',
                     'model_number': 0}},
        {'angles': {'omega': -176.9315, 'phi': -71.2001, 'psi': 162.7491},
         'residue': {'chain': 'A', 'number': 41, 'type': 'PRO',
                     'model_number': 0}},
        {'angles': {'omega': 178.254, 'phi': -61.887, 'psi': -23.1121},
         'residue': {'chain': 'A', 'number': 42, 'type': 'GLY',
                     'model_number': 0}},
        {'angles': {'omega': 174.927, 'phi': -89.7048, 'psi': -2.0085},
         'residue': {'chain': 'A', 'number': 43, 'type': 'ASP',
                     'model_number': 0}},
        {'angles': {'omega': -168.6772, 'phi': -130.3326, 'psi': 60.0079},
         'residue': {'chain': 'A', 'number': 44, 'type': 'TYR',
                     'model_number': 0}},
        {'angles': {'omega': -174.3306, 'phi': -88.7695, 'psi': -2.53},
         'residue': {'chain': 'A', 'number': 45, 'type': 'ALA',
                     'model_number': 0}},
        {'angles': {'omega': 999.9, 'phi': -112.8514, 'psi': 999.9},
         'residue': {'chain': 'A', 'number': 46, 'type': 'ASN',
                     'model_number': 0}}]

    mock_whatif.call.return_value = test_data

    features = WhatifFeatureProvider._get_torsion_angles('1CRN')

    # Since OMEGA is in the ignore list, only 92 features should be created.
    eq_(len(features), 92)


@patch('hope.domain.features.providers.whatif.whatif')
@with_setup(setup, teardown)
def test_get_hydrogen_bonds_1crn_c26w(mock_whatif):
    test_data = [
        {'atom': [{'atom_type': 'N',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 26, 'type': 'CYS'}},
                  {'atom_type': 'O',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 22, 'type': 'PRO'}}],
         'hydrogenbond_parameter': [3.0761, 2.092, 12.4448, 22.9814]},
        {'atom': [{'atom_type': 'N',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 30, 'type': 'THR'}},
                  {'atom_type': 'O',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 26, 'type': 'CYS'}}],
         'hydrogenbond_parameter': [3.0252, 2.2518, 46.8339, 42.0891]},
        {'atom': [{'atom_type': 'OG1',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 30, 'type': 'THR'}},
                  {'atom_type': 'O',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 26, 'type': 'CYS'}}],
         'hydrogenbond_parameter': [2.7371, 1.7827, 21.665, 46.4369]}]
    mock_whatif.call.return_value = test_data

    features = WhatifFeatureProvider._get_hydrogen_bonds('1CRN')
    eq_(len(features), 6)
    eq_(len(
        filter(lambda f: f['type_'] == 'HYDROGEN_BOND', features)), 1)
    eq_(len(
        filter(lambda f: f['type_'] == 'BACKBONE_HYDROGEN_BOND', features)), 5)
    eq_(features[0]['score'], 3.0761)
    eq_(features[1]['score'], 3.0761)
    eq_(features[2]['score'], 3.0252)
    eq_(features[3]['score'], 3.0252)
    eq_(features[4]['score'], 2.7371)
    eq_(features[5]['score'], 2.7371)


@patch('hope.domain.features.providers.whatif.whatif')
@with_setup(setup, teardown)
def test_get_hydrogen_bonds_1crn_t30w(mock_whatif):
    test_data = [
        {'atom': [{'atom_type': 'N',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 30, 'type': 'THR'}},
                  {'atom_type': 'O',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 26, 'type': 'CYS'}}],
         'hydrogenbond_parameter': [3.0252, 2.2518, 46.8339, 42.0891]},
        {'atom': [{'atom_type': 'OG1',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 30, 'type': 'THR'}},
                  {'atom_type': 'O',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 26, 'type': 'CYS'}}],
         'hydrogenbond_parameter': [2.7371, 1.7827, 21.665, 46.4369]},
        {'atom': [{'atom_type': 'N',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 30, 'type': 'THR'}},
                  {'atom_type': 'O',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 27, 'type': 'ALA'}}],
         'hydrogenbond_parameter': [3.1906, 2.41, 45.6102, 80.1138]},
        {'atom': [{'atom_type': 'OG1',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 30, 'type': 'THR'}},
                  {'atom_type': 'O',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 27, 'type': 'ALA'}}],
         'hydrogenbond_parameter': [3.4529, 2.4532, 1.4881, 72.4737]},
        {'atom': [{'atom_type': 'N',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 32, 'type': 'CYS'}},
                  {'atom_type': 'OG1',
                   'residue': {'chain': 'A', 'model_number': 0,
                               'number': 30, 'type': 'THR'}}],
         'hydrogenbond_parameter': [3.1281, 2.1488, 14.1203, 63.7673]}]
    mock_whatif.call.return_value = test_data

    features = WhatifFeatureProvider._get_hydrogen_bonds('1CRN')
    eq_(len(features), 10)
    eq_(len(
        filter(lambda f: f['type_'] == 'HYDROGEN_BOND', features)), 3)
    eq_(len(
        filter(lambda f: f['type_'] == 'BACKBONE_HYDROGEN_BOND', features)), 7)
