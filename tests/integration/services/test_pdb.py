from nose.tools import ok_

from hope.services.pdb import get_pdb_contents


def is_ascii(string):
    return len(string) == len(string.encode())

def test_download_pdb():

    contents = get_pdb_contents('1crn')

    ok_(type(contents) == str)

    ok_(len(contents) > 0)

    ok_(is_ascii(contents))
