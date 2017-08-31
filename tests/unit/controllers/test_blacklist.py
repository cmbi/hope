from io import StringIO

from nose.tools import eq_
from unittest.mock import patch

from hope.controllers.blacklist import blacklist_has_entry, blacklist_add_entry

@patch('%s.open' % __name__)
def test_blacklist(mock_open):
    path = 'test'

    string = StringIO()

    mock_open.return_value = string

    eq_(blacklist_has_entry(path, '1'), False)

    blacklist_add_entry(path, '1')

    eq_(blacklist_has_entry(path, '1'), True)

