from nose.tools import with_setup, ok_


from hope.domain.sequence.providers.uniprot import UniprotSequenceProvider
from hope.domain.features.providers.reprof import ReprofFeatureProvider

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
    cm.disable()

def shutdown():
    cm.enable()


@with_setup(setup, shutdown)
def test_titin():
    ac = 'Q8WZ42'

    seq = UniprotSequenceProvider.get_sequence(ac)
    features = ReprofFeatureProvider.get_features(seq)

    ok_(len(features) > 0)
