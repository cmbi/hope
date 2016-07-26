import logging


class ReportFilter(logging.Filter):
    def __init__(self, report_id):
        super(ReportFilter, self).__init__()
        self._report_id = report_id

    @property
    def report_id(self):
        return self._report_id

    @report_id.setter
    def report_id(self, report_id):
        self._report_id = report_id

    def filter(self, record):
        record.report_id = self._report_id
        return True
