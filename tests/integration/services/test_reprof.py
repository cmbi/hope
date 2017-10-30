from nose.tools import with_setup


from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider

from hope.services.reprof import reprof
from hope.services.uniprot import uniprot

from hope.services.helpers.cache import cache_manager as cm

from hope.settings import (UNIPROT_URL, REPROF_URL,
                           CACHE_REDIS_HOST, CACHE_REDIS_PORT, CACHE_REDIS_DB,
                           CACHE_EXPIRATION_TIME, CACHE_LOCK_TIMEOUT)

def setup():
    reprof.url = REPROF_URL
    uniprot.url = UNIPROT_URL

    cm.redis_hostname = CACHE_REDIS_HOST
    cm.redis_port = CACHE_REDIS_PORT
    cm.redis_db = CACHE_REDIS_DB
    cm.expiration_time = CACHE_EXPIRATION_TIME
    cm.lock_timeout = CACHE_LOCK_TIMEOUT

def shutdown():
    pass


@with_setup(setup, shutdown)
def test_titin():
    ac = 'Q8WZ42'

    seq = UniprotSequenceProvider.get_sequence(ac)
    r = reprof.get(seq, ac)
