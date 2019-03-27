import os
import logging

from hope.storage import storage

_log = logging.getLogger(__name__)


def blacklist_has_entry(entry_id):
    _log.debug("checking blacklist for {}".format(entry_id))

    entry = storage.find_one('blacklisted', {'pdbid': entry_id.lower()})
    return (entry is not None)


def blacklist_add_entry(entry_id):
    _log.debug("blacklisting {}".format(entry_id))

    entry = {'pdbid': entry_id.lower()}
    storage.update('blacklisted', entry, {'$set': entry}, upsert=True)
