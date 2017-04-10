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
        for item in table.header:
            if type(item) == list:
                for element in item:
                    rendered_elements[0].append(element.render(self))
            else:
                rendered_elements[0].append(item.render(self))
        for row in table.rows:
            rendered_elements.append([])
            for item in row:
                if type(item) == list:
                    for element in item:
                        rendered_elements[-1].append(element.render(self))
                else:
                    rendered_elements[-1].append(item.render(self))
        return rendered_elements
