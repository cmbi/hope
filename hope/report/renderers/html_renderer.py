import logging

from flask import url_for

from hope.report.renderers import BaseRenderer


_log = logging.getLogger(__name__)


class HtmlRenderer(BaseRenderer):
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
        for item in list_element.elements:
            html += u'<li>{}</li>'.format(item.render(self))
        html += u'</ul>'
        return html

    def render_string(self, string_element):
        return u'{}'.format(string_element.text)

    def render_text(self, text_element):
        return u'{}'.format(text_element.text)

    def render_image(self, image_element):
        from hope.application import app
        with app.app_context():
            img = url_for(image_element.context, filename=image_element.uri)
        return u'<img src="{}">'.format(img)

    def render_link(self, link_element):
        return u'<a href="{}">{}</a>'.format(link_element.url, link_element.text)
