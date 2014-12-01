from bson.objectid import ObjectId
from nose.tools import eq_, ok_, with_setup

from hope.storage import storage


def setup():
    from hope.default_settings import MONGODB_URI
    storage.uri = MONGODB_URI
    storage.db_name = 'test'
    storage.connect()


def teardown():
    storage.remove('test_documents')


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
