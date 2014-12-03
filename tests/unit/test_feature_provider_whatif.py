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

    provider = WhatifFeatureProvider()
    features = provider._get_residue_dssp('1crn')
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
