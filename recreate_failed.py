import logging

from hope.storage import storage
from hope.controllers.report import get_overal_status, get_status, recreate_report
from hope.application import app, celery

_log = logging.getLogger(__name__)


def list_failed():
    reports = []
    for report in storage.find('reports', {}):
        status = get_overal_status(get_status(report))
        if status == 'FAILURE':
            reports.append(report)
    return reports


for report in list_failed():
    _log.info("recreating {}".format(report['_id']))
    recreate_report(report)
