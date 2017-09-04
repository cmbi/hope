from io import StringIO

from nose.tools import eq_
from unittest.mock import patch

from hope.controllers.blacklist import blacklist_has_entry, blacklist_add_entry


@patch('hope.controllers.blacklist.open')
@patch('os.path.isfile')
def test_blacklist(mock_isfile, mock_open):

    path = 'test'

    class Unclosable(object):
        def __init__(self):
            self.string = ''

        def read(self):
            return self.string

        def write(self, content):
            self.string += content

        def __enter__(self, *args, **kwargs):
            return self

        def __exit__(*args, **kwargs):
            pass

    unclosable = Unclosable()

    mock_isfile.return_value = True
    mock_open.return_value = unclosable

    eq_(blacklist_has_entry(path, '1'), False)

    blacklist_add_entry(path, '1')

    eq_(blacklist_has_entry(path, '1'), True)

