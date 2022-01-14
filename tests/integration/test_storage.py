import logging

from uuid import uuid4

from bson.objectid import ObjectId
from nose.tools import eq_, ok_, with_setup

from hope.models import AminoAcid
from hope.storage import Gateway, storage


_log = logging.getLogger(__name__)


def setup():
    from hope.settings import MONGODB_URI
    storage.uri = MONGODB_URI
    storage.db_name = 'test_{}'.format(uuid4())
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
    ok_(isinstance(ids[0], ObjectId))

    matches = storage.find('test_documents', {'f1': 'v1'})
    eq_(len(matches), 1)


@with_setup(setup, teardown)
def test_aggregate():
    td0 = {'f1': 'v0'}
    td1 = {'f1': 'v1'}
    td2 = {'f1': 'v2'}
    td3 = {'f1': 'v3'}
    td4 = {'f1': 'v4'}
    td5 = {'f1': 'v5'}
    td6 = {'f1': 'v6'}
    td7 = {'f1': 'v7'}
    td8 = {'f1': 'v8'}
    td9 = {'f1': 'v9'}
    storage.insert('test_documents', [td0, td1, td2, td3, td4,
                                      td5, td6, td7, td8, td9])
    matches = storage.aggregate('test_documents', [{'$skip': 5}, {'$limit': 5}])
    eq_(len(matches), 5)
    eq_(matches[0]['f1'], 'v5')
    eq_(matches[1]['f1'], 'v6')
    eq_(matches[2]['f1'], 'v7')
    eq_(matches[3]['f1'], 'v8')
    eq_(matches[4]['f1'], 'v9')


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


@with_setup(setup, teardown)
def test_enum_transform():
    aa = AminoAcid.make_from_letter('G')
    storage.insert('reports', {'aa': aa})
    d = storage.find_one('reports', {})
    eq_(d['aa'], aa)


@with_setup(setup, teardown)
def test_update():
    task_id = "88f46297-41f8-436f-8c35-260fb77553b7"

    report_id = storage.insert("reports", {"tasks": [{"name": "blast", "id": None}]})
    storage.update("reports", {'_id': report_id, 'tasks.name': 'blast'},
                   {'$set': {'tasks.$.id': task_id}})
    report = storage.find_one("reports", {"_id": report_id})

    _log.debug(f"report is now {report}")

    task_id_value = report["tasks"][0]["id"]
    assert task_id_value == task_id, f"task id is {task_id_value}"
