# TODO: Document that child classes must call these base class methods first.
class BaseRenderer(object):
    def render_report(self, report):
        rendered_sections = []
        for section in report.sections:
            rs = section.render(self)
            # If the section is empty, don't include it
            if not rs: continue
            rendered_sections.append(rs)
        return rendered_sections

    def render_section(self, section):
        rendered_elements = []
        for element in section.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements

    def render_paragraph(self, paragraph):
        rendered_elements = []
        for element in paragraph.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements

    def render_list(self, list_):
        rendered_elements = []
        for element in list_.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements
