import os

import logging

_log = logging.getLogger(__name__)


def blacklist_has_entry(path, entry_id):
    if os.path.isfile(path):
        with open(path, 'r') as f:
            return entry_id in f.read().split()

    return False


def blacklist_add_entry(path, entry_id):
    _log.debug("blacklisting %s to %s" % (entry_id, path))

    if not blacklist_has_entry(path, entry_id):
        with open(path, 'a') as f:
            f.write('%s\n' % entry_id)
