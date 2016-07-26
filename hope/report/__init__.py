from hope.report.renderers import ReportRendererFactory, HtmlReportRenderer
from hope.report.models import Report
from hope.report.models import MethodSectionFactory
from hope.report.models import AminoAcidSectionFactory
from hope.report.models import ActiveSiteSectionFactory
from hope.report.models import ContactsSectionFactory
from hope.report.models import StructureSectionFactory
from hope.report.models import VariantsSectionFactory
from hope.report.models import ConservationSectionFactory
from hope.report.models import DomainsSectionFactory
from hope.report.models import MotifsSectionFactory
from hope.report.models import ModificationsSectionFactory
from hope.report.models import AminoAcidPropertiesSectionFactory
from hope.report.models import ImagesSectionFactory
from hope.report.models import MoviesSectionFactory
from hope.report.models import CitationSectionFactory


# TODO: docstrings
# TODO: logging
# TODO: enums for type

class ReportGenerator(object):
    def __init__(self):
        self._report_renderer_factory = ReportRendererFactory()
        self._report_renderer_factory.register_renderer("html", HtmlReportRenderer())

    def get_renderer_types(self):
        return self._report_renderer_factory.get_renderer_types()

    def generate_report(self, job, renderer_type):
        renderer = self._report_renderer_factory.get_renderer(renderer_type)

        # Add section factories
        section_factories = []
        section_factories.append(MethodSectionFactory(job))
        section_factories.append(AminoAcidSectionFactory(job))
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
        #
        # Only include section factories for sections that are required for
        # the report for the given job.
        report = Report(job)
        for factory in section_factories:
            if factory.is_required():
                report.add_section(factory.make_section())
        return report.render(renderer)
