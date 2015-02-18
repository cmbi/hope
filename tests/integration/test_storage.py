from bson.objectid import ObjectId
from nose.tools import eq_, ok_, with_setup

from hope.storage import Gateway, storage


def setup():
    from hope.default_settings import MONGODB_URI
    storage.uri = MONGODB_URI
    storage.db_name = 'test'
    storage.connect()


def teardown():
    storage.remove('test_documents')
    storage.remove('reports')
    storage.remove('sequences')
    storage.remove('features')


@with_setup(setup, teardown)
def test_insert_single():
    td1 = {'f1': 'v1', 'f2': 'v2'}
    ids = storage.insert('test_documents', td1)
    ok_(isinstance(ids, ObjectId))

    matches = storage.find('test_documents', {'f1': 'v1'})
    eq_(len(matches), 1)


@with_setup(setup, teardown)
def test_insert_multiple():
    td1 = {'f1': 'v1', 'f2': 'v2'}
    td2 = {'f3': 'v4', 'f4': 'v5'}
    ids = storage.insert('test_documents', [td1, td2])
    ok_(isinstance(ids, list))
    eq_(len(ids), 2)

    matches = storage.find('test_documents', {'f1': 'v1'})
    eq_(len(matches), 1)


@with_setup(setup, teardown)
def test_find_one_when_multiple():
    td1 = {'f1': 'v1'}
    td2 = {'f1': 'v1'}
    ids = storage.insert('test_documents', [td1, td2])
    ok_(isinstance(ids, list))
    eq_(len(ids), 2)

    match = storage.find_one('test_documents', {'f1': 'v1'})
    eq_(match['f1'], 'v1')


@with_setup(setup, teardown)
def test_insert_features():
    report1 = {'sequence': 'fake'}
    report1_id = storage.insert('reports', report1)
    report2 = {'sequence': 'fake'}
    report2_id = storage.insert('reports', report2)
    s1 = {'residues': 'AMELK', 'source': 'user',
          'report_id': ObjectId(report1_id)}
    storage.insert('sequences', s1)
    s2 = {'residues': 'AMELK', 'source': 'user',
          'report_id': ObjectId(report2_id)}
    s2_id = storage.insert('sequences', s2)

    features = [
        {'f1': 'v1'},
        {'f1': 'v2'},
    ]
    Gateway.insert_features(features, 'user', report2_id)

    s2_fts = storage.find('features', {'sequence_id': ObjectId(s2_id)})
    eq_(len(s2_fts), 2)
