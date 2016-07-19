from hope.report.renderers import ReportRendererFactory, HtmlReportRenderer

# TODO: docstrings
# TODO: logging

class ReportGenerator(object):
    def __init__(self):
        self._report_renderer_factory = ReportRendererFactory()
        self._report_renderer_factory.register("html", HtmlReportRenderer())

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
        for factory in self._section_factories:
            if factory.is_required():
                report.add_section(factory.make_section())
        return self._report.render(renderer)
