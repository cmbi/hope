import logging

from hope.report import Report
from hope.report.renderers import HtmlRenderer, RendererFactory
from hope.report.factories import *


_log = logging.getLogger(__name__)


class ReportGenerator(object):
    def __init__(self):
        self._renderer_factory = RendererFactory()
        self._renderer_factory.register_renderer(
            Report.Type.HTML, HtmlRenderer()
        )

    def get_renderer_types(self):
        return self._renderer_factory.get_renderer_types()

    def generate_report(self, job, report_type):
        assert isinstance(report_type, Report.Type)
        _log.info("Generating {} report".format(report_type.name))

        renderer = self._renderer_factory.get_renderer(report_type)

        # Add section factories
        section_factories = []
        section_factories.append(MethodSectionFactory(job))
        section_factories.append(AminoAcidSectionFactory(job))
        section_factories.append(ActiveSiteSectionFactory(job))
        section_factories.append(ContactsSectionFactory(job))
        section_factories.append(StructureSectionFactory(job))
        section_factories.append(VariantsSectionFactory(job))
        section_factories.append(ConservationSectionFactory(job))
        section_factories.append(DomainsSectionFactory(job))
        section_factories.append(MotifsSectionFactory(job))
        section_factories.append(ModificationsSectionFactory(job))
        section_factories.append(AminoAcidPropertiesSectionFactory(job))
        section_factories.append(ImagesSectionFactory(job))
        section_factories.append(MoviesSectionFactory(job))
        section_factories.append(CitationSectionFactory(job))

        # Create report
        report = Report(job)
        for factory in section_factories:
            _log.debug("Making section with {}".format(factory.__class__.__name__))
            report.add_section(factory.make_section())
        return report.render(renderer)
