import tempfile
import os

from nose.tools import eq_

from hope.controllers.blacklist import blacklist_has_entry, blacklist_add_entry


def test_blacklist():

    path = tempfile.mktemp()

    try:
        eq_(blacklist_has_entry(path, '1'), False)

        blacklist_add_entry(path, '1')

        eq_(blacklist_has_entry(path, '1'), True)
    finally:
        if os.path.isfile(path):
            os.remove(path)
