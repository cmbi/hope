from typing import Optional
import requests
from time import time, sleep

from hope.services.types import ServiceError


class VepClient:
    def __init__(self, uri: Optional[str] = None, timeout: Optional[float] = None):
        self._uri = uri
        self._timeout = timeout

    @property
    def uri(self):
        return self._uri

    @uri.setter
    def uri(self, value: str):
        self._uri = value

    @property
    def timeout(self):
        return self._timeout

    @timeout.setter
    def timeout(self, value: float):
        self._timeout = value

    def get_for_variant(self, sequence: str, position: int, variant: str):

        data = {"sequence": sequence,
                "position": position,
                "variant": variant}

        r = requests.post(f"{self._uri}/api/submit/", json=data)
        r.raise_for_status()

        job_id = r.text

        t0 = time()
        while (time() - t0) < self._timeout:

            r = requests.get(f"{self._uri}/api/status/{job_id}/")
            r.raise_for_status()

            status = r.text
            if status == "FAILURE":
                raise ServiceError("job got status FAILURE")

            elif status == "SUCCESS":
                r = requests.get(f"{self._uri}/api/result/{job_id}/")
                r.raise_for_status()
                return r.json()
            else:
                sleep(1.0)

        raise TimeoutError("timeout exceeded")


vep = VepClient()
