import os
import fcntl

import logging

_log = logging.getLogger(__name__)


def blacklist_has_entry(path, entry_id):
    if os.path.isfile(path):
        with open(path, 'r') as f:
            ids = f.read().split()
            return entry_id in ids

    return False


def blacklist_add_entry(path, entry_id):
    _log.debug("blacklisting %s to %s" % (entry_id, path))

    if not blacklist_has_entry(path, entry_id):
        with open(path, 'a') as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            f.write('%s\n' % entry_id)
            fcntl.flock(g, fcntl.LOCK_UN)
