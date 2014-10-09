import logging

from dogpile.cache import make_region


_log = logging.getLogger(__name__)


cache_regions = {
    'redis': None,
}


def get_cache_config():
    config = {
        'cache.redis.backend': 'dogpile.cache.redis',
        'cache.redis.expiration_time': 2592000,  # 30 days
        'cache.redis.arguments.host': 'localhost',
        'cache.redis.arguments.port': 6379,
        'cache.redis.arguments.db': 9,
        'cache.redis.arguments.distributed_lock': True,
    }
    return config


def cache(name):
    def wrapped(f):
        def new_f(*args, **kwargs):
            if name not in cache_regions:
                raise ValueError("'{}' is not a valid cache".format(name))

            if cache_regions[name] is None:
                cache_regions[name] = make_region()
                cache_regions[name].configure_from_config(
                    get_cache_config(), 'cache.{}.'.format(name))
            region = cache_regions[name]
            region_decorator = region.cache_on_arguments()

            return region_decorator(f)(*args, **kwargs)
        new_f.__name__ = f.__name__
        return new_f
    return wrapped
