import tempfile
import os

from nose.tools import eq_, with_setup

from hope.controllers.blacklist import blacklist_has_entry, blacklist_add_entry
from hope.settings import MONGODB_URI
from hope.storage import storage


def setup():
    storage.db_name = 'test'
    storage.uri = MONGODB_URI
    storage.connect()


def teardown():
    storage.remove('blacklisted', {})


@with_setup(setup, teardown)
def test_blacklist():

    eq_(blacklist_has_entry('1'), False)

    blacklist_add_entry('1')

    eq_(blacklist_has_entry('1'), True)

    blacklist_add_entry('1')

    eq_(blacklist_has_entry('1'), True)
