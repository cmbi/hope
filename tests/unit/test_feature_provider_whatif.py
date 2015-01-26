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
