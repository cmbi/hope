from mock import MagicMock

from nose.tools import eq_, ok_

# TODO: models in a single module?
from hope.models.job import Job
from hope.report.models import Report, Section, FText, Link, Image, List
from hope.report.renderers import HtmlReportRenderer

def test_html_report_renderer():
    # This represents a job with no structure
    job = Job('ABCDEFG', 5, 'P')
    report = Report(job)

    section_a = Section('Section A')
    section_a.add(FText('Some fixed text'))
    section_a.add(Link('A link to HOPE', 'http://www.cmbi.umcn.nl/hope'))
    section_a.add(Image('path/to/image.png'))
    section_a.add(List(['one', 'two', 'three']))

    section_b = Section('Section B')
    section_b.add(FText('Some more fixed text'))
    section_b.add(Link('A link to MRS', 'http://mrs.cmbi.umcn.nl'))
    section_b.add(Image('path/to/another_image.png'))
    section_b.add(List(['five', 'six', 'seven']))

    report.add_section(section_a)
    report.add_section(section_b)

    renderer = HtmlReportRenderer()
    output = renderer.render_report(report)
    assert False
