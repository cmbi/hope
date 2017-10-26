from io import StringIO

from nose.tools import eq_
from unittest.mock import patch

from hope.controllers.blacklist import blacklist_has_entry, blacklist_add_entry


@patch('hope.controllers.blacklist.FileLock')
@patch('hope.controllers.blacklist.open')
@patch('os.path.isfile')
@patch('os.remove')
def test_blacklist(mock_remove, mock_isfile,
                   mock_open, mock_filelock):

    path = 'test'

    def do_nothing(*args, **kwargs):
        pass

    class Unclosable(object):
        def __init__(self):
            self.string = ''
            self.enters = 0
            self.exits = 0

        def read(self):
            return self.string

        def write(self, content):
            self.string += content

        def __enter__(self, *args, **kwargs):
            self.enters += 1
            return self

        def __exit__(self, *args, **kwargs):
            self.exits += 1

    lock = Unclosable()
    mock_filelock.return_value = lock

    mock_isfile.return_value = True
    mock_remove.side_effect = do_nothing
    mock_open.return_value = Unclosable()

    eq_(blacklist_has_entry(path, '1'), False)

    blacklist_add_entry(path, '1')

    eq_(blacklist_has_entry(path, '1'), True)

    eq_(lock.enters, 1)
    eq_(lock.exits, 1)
