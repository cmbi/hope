import logging


_log = logging.getLogger(__name__)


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
        return u''.join(sections)

    # TODO: Section should be in <section> tags
    def render_section(self, section):
        _log.info("Rendering section: {}".format(section.title))

        elements = super(self.__class__, self).render_section(section)
        if not elements:
            _log.debug("Section {} is empty; skipping".format(section.title))
            return None
        return u'<h3>{}</h3>\n'.format(section.title) + u'\n'.join(elements)

    def render_paragraph(self, paragraph):
        rendered_elements = []
        for element in paragraph.elements:
            rendered_elements.append(element.render(self))
        html_elements = '\n'.join(rendered_elements)
        return u'<p>{}<p>'.format(html_elements)

    def render_list(self, list_element):
        html = u'<ul>'
        for item in list_element.items:
            html += u'<li>{}</li>'.format(item.render(self))
        html += u'</ul>'
        return html

    def render_ftext(self, ftext_element):
        return u'{}'.format(ftext_element.text)

    def render_text(self, text_element):
        return u'{}'.format(text_element.text)

    def render_image(self, image_element):
        return u'<img src="{}">'.format(image_element.uri)

    def render_link(self, link_element):
        return u'<a href="{}">{}</a>'.format(link_element.url, link_element.text)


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

    def render_paragraph(self, paragraph):
        raise NotImplemented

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
