class ReportRenderer(object):
    def render_begin(self): pass
    def render_end(self): pass
    def render_text(self, text_element): pass
    def render_ftext(self, ftext_element): pass
    def render_image(self, image_element): pass
    def render_list(self, list_element): pass
    def render_link(self, link_element): pass
    def render_section(self, section_element): pass


class HtmlReportRenderer(object):
    def render_begin(self):
        raise NotImplemented

    def render_end(self):
        raise NotImplemented

    def render_ftext(self, ftext_element):
        raise NotImplemented

    def render_text(self, text_element):
        raise NotImplemented

    def render_image(self, image_element):
        raise NotImplemented

    def render_link(self, link_element):
        raise NotImplemented

    def render_list(self, list_element):
        raise NotImplemented

    def render_section(self, section_element):
        raise NotImplemented


class TestReportRenderer(object):
    """
    Renders the report in a ??? to aid testing.

    Each element is rendererd as a dict. Each element has a `type` field in
    addition to fields specific to the type.
    fields:

    This renderer is never registered with the ReportRendererFactory and should
    not be used in production code. It is only intended to aid testing.
    """

    def render_begin(self):
        return {'type': 'begin'}

    def render_end(self):
        return {'type': 'end'}

    def render_text(self, text_element):
        return {
            'type': 'text',
            'text': text_element.text,
        }

    def render_ftext(self, ftext_element):
        return {
            'type': 'text',
            'text': ftext_element.text,
        }

    def render_image(self, image_element):
        return {
            'type': 'image',
            'image': image_element.uri,
        }

    def render_link(self, link_element):
        return {
            'type': 'link',
            'text': link_element.text,
            'url': link_element.url,
        }

    def render_list(self, list_element):
        return {
            'type': 'list',
            'items': list_element.items,
        }

    def render_section(self, section_element):
        return {
            'type': 'section',
            'title': section_element.title,
        }


class ReportRendererFactory(object):
    def __init__(self):
        self._renderers = {}

    def register_renderer(self, renderer_type, renderer):
        self._renderers[renderer_type] = renderer

    def get_renderer_types(self):
        return self._renderers.keys()

    def get_renderer(self, renderer_type):
        return self._renderers[renderer_type]

    def is_valid_renderer_type(self, renderer_type):
        return renderer_type in self._renderers.keys()
