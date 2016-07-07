from hope.report.renderers import ReportRendererFactory, HtmlReportRenderer
from hope.report.models import ReportFactory

# TODO: docstrings
# TODO: logging

class ReportGenerator(object):
    """
    A facade to the reporting module.
    """

    def __init__(self):
        self._report_renderer_factory = ReportRendererFactory()
        self._report_renderer_factory.register("html", HtmlReportRenderer())

    def get_renderer_types(self):
        return self._report_renderer_factory.get_renderer_types()

    def generate_report(self, job, renderer_type):
        # TODO: Could check if the job has finished. Keep things decoupled
        # though.

        report_factory = ReportFactory(job, self._report_renderer_factory)
        report = report_factory.create()
        return report.render(renderer_type)
