# TODO: Document that child classes must call these base class methods first.
class ReportRenderer(object):
    def render_report(self, report):
        rendered_sections = []
        for section in report.sections:
            rs = section.render(self)
            if not rs: continue
            rendered_sections.append(rs)
        return rendered_sections

    def render_section(self, section):
        rendered_elements = []
        for element in section.elements:
            rendered_elements.append(element.render(self))
        return rendered_elements


class HtmlReportRenderer(ReportRenderer):
    def render_report(self, report):
        sections = super(self.__class__, self).render_report(report)
        return ''.join(sections)

    def render_section(self, section):
        elements = super(self.__class__, self).render_section(section)

        # Don't include empty sections
        if not elements: return None

        return '<h3>{}</h3>\n'.format(section.title) + '\n'.join(elements)

    def render_ftext(self, ftext_element):
        return u'<p>{}</p>'.format(ftext_element.text)

    def render_text(self, text_element):
        return u'<p>{}</p>'.format(text_element.text)

    def render_image(self, image_element):
        return u'<img src="{}">'.format(image_element.uri)

    def render_link(self, link_element):
        return u'<a href="{}">{}</a>'.format(link_element.url, link_element.text)

    def render_list(self, list_element):
        html = u'<ul>'
        for item in list_element.items:
            html += u'<li>{}</li>'.format(item)
        html += u'</ul>'
        return html


class TestReportRenderer(ReportRenderer):
    """
    Renders the report in a ??? to aid testing.

    Each element is rendererd as a dict. Each element has a `type` field in
    addition to fields specific to the type.
    fields:

    This renderer is never registered with the ReportRendererFactory and should
    not be used in production code. It is only intended to aid testing.
    """

    def render_report(self, report):
        sections = super(self.__class__, self).render_report(report)
        return {'type': 'report', 'num_sections': len(sections)}

    def render_section(self, section):
        elements = super(self.__class__, self).render_section(section)
        return {'type': 'section', 'title': section.title, 'num_elements': len(elements)}

    def render_text(self, text_element):
        return {'type': 'text', 'text': text_element.text}

    def render_ftext(self, ftext_element):
        return {'type': 'text', 'text': ftext_element.text}

    def render_image(self, image_element):
        return {'type': 'image', 'image': image_element.uri}

    def render_link(self, link_element):
        return {'type': 'link', 'text': link_element.text, 'url': link_element.url}

    def render_list(self, list_element):
        return {'type': 'list', 'items': list_element.items}


class ReportRendererFactory(object):
    def __init__(self):
        self._renderers = {}

    def register_renderer(self, renderer_type, renderer):
        self._renderers[renderer_type] = renderer

    def get_renderer_types(self):
        return self._renderers.keys()

    def get_renderer(self, renderer_type):
        if renderer_type not in self._renderers.keys():
            raise ValueError("Renderer type '{}' unknown".format(renderer_type))
        return self._renderers[renderer_type]
