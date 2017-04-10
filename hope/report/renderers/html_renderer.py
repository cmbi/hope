import logging

from flask import url_for

from hope.report.renderers import BaseRenderer


_log = logging.getLogger(__name__)


class HtmlRenderer(BaseRenderer):
    def render_report(self, report):
        sections = super(self.__class__, self).render_report(report)

        return ''.join(sections)

    def render_section(self, section):
        _log.info("Rendering section: {}".format(section.title))

        elements = super(self.__class__, self).render_section(section)
        return '<section><h3>{}</h3>{}</section>\n'.format(
            section.title, '\n'.join(elements))

    def render_paragraph(self, paragraph):
        rendered_elements = []
        for element in paragraph.elements:
            rendered_elements.append(element.render(self))
        html_elements = '\n'.join(rendered_elements)
        return '<p>{}<p>'.format(html_elements)

    def render_table(self, table_element):
        html = '<table>'
        html += '<thead>'
        html += '<tr>'
        for item in table_element.header:
            if type(item) == list:
                html += '<th>'
                for element in item:
                    html += element.render(self)
                html += '</th>'
            else:
                html += '<th>{}</th>'.format(item.render(self))
        html += '</tr>'
        html += '</thead>'
        html += '<tbody>'
        for row in table_element.rows:
            html += '<tr>'
            for item in row:
                if type(item) == list:
                    html += '<td>'
                    for element in item:
                        html += element.render(self)
                    html += '</td>'
                else:
                    html += '<td>{}</td>'.format(item.render(self))
            html += '</tr>'
        html += '</tbody>'
        html += '</table>'
        return html

    def render_list(self, list_element):
        html = '<ul>'
        for item in list_element.elements:
            html += '<li>{}</li>'.format(item.render(self))
        html += '</ul>'
        return html

    def render_string(self, string_element):
        return '{}'.format(string_element.text)

    def render_text(self, text_element):
        return '{}'.format(text_element.text)

    def render_image(self, image_element):
        # Import the app to get the flask context for url_for. Must be done
        # here to avoid circular dependency.
        from hope.application import app
        with app.app_context():
            img = url_for(image_element.context, filename=image_element.uri)
        return '<img src="{}">'.format(img)

    def render_link(self, link_element):
        return '<a href="{}">{}</a>'.format(link_element.url, link_element.text)
