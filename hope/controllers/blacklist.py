import os
from filelock import FileLock

import logging

_log = logging.getLogger(__name__)


def blacklist_has_entry(path, entry_id):
    if os.path.isfile(path):
        with open(path, 'r') as f:
            ids = f.read().lower().split()
            return entry_id.lower() in ids

    return False


def blacklist_add_entry(path, entry_id):
    _log.debug("blacklisting %s to %s" % (entry_id, path))

    if not blacklist_has_entry(path, entry_id):

        lock_path = path + '-lock'
        try:
            with FileLock(lock_path):
                with open(path, 'a') as f:
                    f.write('%s\n' % entry_id)
        finally:
            if os.path.isfile(lock_path):
                os.remove(lock_path)
