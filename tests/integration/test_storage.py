from bson.objectid import ObjectId
from namedlist import namedlist
from nose.tools import eq_, ok_, with_setup

from hope.storage import storage


TestDocument = namedlist('TestDocument', 'f1 f2')


def setup():
    from hope.default_settings import MONGODB_URI
    storage.uri = MONGODB_URI
    storage.db_name = 'test'
    storage.connect()


def teardown():
    storage.remove('test_documents')


@with_setup(setup, teardown)
def test_insert_single():
    td1 = TestDocument('v1', 'v2')
    ids = storage.insert('test_documents', td1._asdict())
    ok_(isinstance(ids, ObjectId))

    matches = storage.find('test_documents', {'f1': 'v1'})
    eq_(len(matches), 1)


@with_setup(setup, teardown)
def test_insert_multiple():
    td1 = TestDocument('v1', 'v2')
    td2 = TestDocument('v4', 'v5')
    ids = storage.insert('test_documents', [td1._asdict(), td2._asdict()])
    ok_(isinstance(ids, list))
    eq_(len(ids), 2)

    matches = storage.find('test_documents', {'f1': 'v1'})
    eq_(len(matches), 1)
