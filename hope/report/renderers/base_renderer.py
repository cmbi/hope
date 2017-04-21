import logging

_log = logging.getLogger(__name__)


class BaseRenderer(object):

    def render_report(self, report):
        """
        Renders each section in the report

        If a section is empty it is skipped, preventing empty output in the
        report.

        Concrete renderers should call this method first.
        """
        rendered_sections = []
        for section in report.sections:
            if section.empty(): continue
            rendered_sections.append(section.render(self))
        return rendered_sections

    def render_section(self, section):
        """
        Renders each element in the section

        Concrete renderers should call this method first.
        """
        _log.debug("Rendering {} elements in section {}".format(
            len(section.elements), section.title))

        rendered_elements = []
        for element in section.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements

    def render_paragraph(self, paragraph):
        """
        Renders each element in the paragraph.

        Concrete renderers should call this method first.
        """
        rendered_elements = []
        for element in paragraph.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements

    def render_list(self, list_):
        """
        Renders each element in the list.

        Concrete renderers should call this method first.
        """
        rendered_elements = []
        for element in list_.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements

    def render_table(self, table):
        """
        Renders the header and rows of the table.

        Concrete renderers should call this method first.
        """
        rendered_elements = [[]]
        for cell in table.header:
            rendered_elements[0].append(cell.render(self))
        for row in table.rows:
            rendered_elements.append([])
            for cell in row:
                rendered_elements[-1].append(cell.render(self))
        return rendered_elements

    def render_table_cell(self, table_cell):
        """
        Renders the content of a table cell.

        Concrete renderers should call this method first.
        """
        rendered_elements = []
        for element in table_cell.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements

    def render_carousel(self, carousel):
        """
        Renders the slides of the carousel.

        Concrete renderers should call this method first.
        """
        rendered_slides = []
        for slide in carousel.slides:
            rendered_slides.append(slide.render(self))
        return rendered_slides

    def render_carousel_slide(self, slide):
        """
        Renders each element in the slide.

        Concrete renderers should call this method first.
        """
        rendered_elements = []
        for element in slide.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements
