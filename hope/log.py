import logging


class JobFilter(logging.Filter):
    def __init__(self, job_id):
        super(self.__class__, self).__init__()
        self._job_id = job_id

    @property
    def job_id(self):
        return self._job_id

    @job_id.setter
    def job_id(self, job_id):
        self._job_id = job_id

    def filter(self, record):
        record.job_id = self._job_id
        return True
