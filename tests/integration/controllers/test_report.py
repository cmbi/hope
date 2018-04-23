import bson

from nose.tools import with_setup, eq_

from hope.storage import storage
from hope.settings import MONGODB_URI
from hope.controllers.report import forget_structure_unless_user_submitted


def setup():
    storage.db_name = 'test'
    storage.uri = MONGODB_URI
    storage.connect()


def teardown():
    storage.remove('reports', {})
    storage.remove('sequences', {})
    storage.remove('features', {})
    storage.remove('blacklisted', {})


@with_setup(setup, teardown)
def test_forget_structure_unless_user_submitted():

    report_id = bson.objectid.ObjectId(b'this-is-fake')

    storage.insert('reports', {'_id': report_id,
                               'structure': {'ac_code': '1XXX'}
                               })
    forget_structure_unless_user_submitted(report_id)

    report = storage.find_one('reports', {'_id': report_id})

    eq_(report['structure'], None)

    storage.update('reports', {'_id': report_id},
                   {'$set':
                       {'structure': {'ac_code': '1XXX',
                                      'user_submitted': True}
                        }
                   })
    forget_structure_unless_user_submitted(report_id)

    report = storage.find_one('reports', {'_id': report_id})

    eq_(report['structure'], {'ac_code': '1XXX', 'user_submitted': True})
