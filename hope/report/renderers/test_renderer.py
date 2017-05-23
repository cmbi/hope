from hope.report.renderers import BaseRenderer


class TestRenderer(BaseRenderer):
    """
    Renders the report to a dict for testing.

    Each element is rendererd as a dict. Each element has a `type` field in
    addition to fields specific to the type.

    This renderer is never registered with the ReportRendererFactory and should
    not be used in production code. It is only intended to aid testing.
    """

    def render_report(self, report):
        sections = super(self.__class__, self).render_report(report)
        return {'type': 'report', 'sections': sections}

    def render_section(self, section):
        elements = super(self.__class__, self).render_section(section)
        return {'type': 'section', 'title': section.title,
                'elements': elements}

    def render_paragraph(self, paragraph):
        elements = super(self.__class__, self).render_paragraph(paragraph)
        return {'type': 'paragraph', 'elements': elements}

    def render_table(self, table_element):
        rows = super(self.__class__, self).render_table(table_element)
        return {'type': 'table', 'rows': rows}

    def render_table_cell(self, table_cell_element):
        elements = super(self.__class__, self).render_list(table_cell_element)
        return {'type': 'table_cell', 'elements': elements}

    def render_carousel(self, carousel_element):
        slides = super(self.__class__, self).render_carousel(carousel_element)
        return {'type': 'carousel', 'slides': slides}

    def render_carousel_slide(self, slide_element):
        elements =  super(self.__class__, self).render_carousel_slide(slide_element)
        return {'type': 'carouse_slide', 'elements': elements}

    def render_list(self, list_element):
        elements = super(self.__class__, self).render_list(list_element)
        return {'type': 'list', 'elements': elements}

    def render_text(self, text_element):
        return {'type': 'text', 'text': text_element.text}

    def render_string(self, string_element):
        return {'type': 'text', 'text': string_element.text}

    def render_image(self, image_element):
        return {'type': 'image', 'uri': image_element.uri}

    def render_lazy_image(self, image_element):
        return {'type': 'lazy_image', 'uri': image_element.uri}

    def render_link(self, link_element):
        return {'type': 'link', 'text': link_element.text,
                'url': link_element.url}
