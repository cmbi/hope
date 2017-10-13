import logging

from dogpile.cache import make_region
from dogpile.cache.util import function_key_generator


from hope.controllers.timeout import run_with_timeout, TimeoutError

__all__ = ['cache_manager']


_log = logging.getLogger(__name__)


class CacheManager(object):
    def __init__(self, config=None):
        self.regions = {}
        if config is not None:
            self.load_config(config)
        self.response_timeout = None

    def load_config(self, config):
        for region, config in list(config.items()):
            self.regions[region] = make_region().configure_from_config(
                config, '{}.'.format(region))

    def reset(self):
        self.regions = {}

    def delete(self, name, f, *args, **kwargs):
        if self.regions == {}:
            raise ValueError("CacheManager hasn't been configured")

        if name not in self.regions:
            raise ValueError("'{}' is not a valid cache".format(name))

        region = self.regions[name]
        assert region is not None

        key = function_key_generator(None, f)(*args, **kwargs)
        region.delete(key)

    def cache(self, name):
        def wrapped(f):
            def new_f(*args, **kwargs):
                if self.regions == {}:
                    raise ValueError("CacheManager hasn't been configured")

                if name not in self.regions:
                    raise ValueError("'{}' is not a valid cache".format(name))

                region = self.regions[name]
                assert region is not None

                region_decorator = region.cache_on_arguments()

                if self.response_timeout is not None:
                    # Default to the original function if the timeout expires:
                    try:
                        return run_with_timeout(self.response_timeout, region_decorator(f), *args, **kwargs)
                    except TimeoutError:
                        return f(*args, **kwargs)
                else:
                    return region_decorator(f)(*args, **kwargs)

            # Must make sure that new_f gets the same import path as f
            # for function_key_generator to work.
            new_f.__name__ = f.__name__
            new_f.__module__ = f.__module__
            return new_f
        return wrapped


cache_manager = CacheManager()
