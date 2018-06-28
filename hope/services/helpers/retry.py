from time import sleep
import requests

from hope.services.types import ServiceError


class RequestRetrier(object):
    def __init__(self, interval=0.0, retries=1):
        self._interval = interval
        self._retries = retries

    @property
    def interval(self):
        return self._interval

    @interval.setter
    def interval(self, interval):
        self._interval = interval

    @property
    def retries(self):
        return self._retries

    @retries.setter
    def retries(self, retries):
        self._retries = retries

    def get(self, url):

        n = 0
        while True:
            try:
                return requests.get(url, stream=True)
            except Exception as ex:
                if n < self._retries:
                    n += 1
                    sleep(self._interval)
                else:
                    raise ServiceError("failed to retrieve {} after {} attempts: {}".format(url, self._retries, ex))


request_retrier = RequestRetrier()
