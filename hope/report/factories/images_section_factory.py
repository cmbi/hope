import os
from hope.report.elements import *
from flask import current_app


class ImagesSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Images")

        images = self._job.get_images()

        if images:
            if 'overview.png' in images:
                section.add(LoadingImage(images['overview.png'], 'report.yasara_file'))
                p1 = Paragraph()
                p1.add(Text('images', 'overview'))
                section.add(p1)

            if 'grey.png' in images:
                section.add(LoadingImage(images['grey.png'], 'report.yasara_file'))
                p2 = Paragraph()
                p2.add(Text('images', 'grey'))
                section.add(p2)

            if 'zoom.png' in images:
                section.add(LoadingImage(images['zoom.png'], 'report.yasara_file'))
                p3 = Paragraph()
                p3.add(Text('images', 'zoom'))
                section.add(p3)

            if 'zoom2.png' in images:
                section.add(LoadingImage(images['zoom2.png'], 'report.yasara_file'))
                p4 = Paragraph()
                p4.add(Text('images', 'zoom2'))
                section.add(p4)

            if 'zoom3.png' in images:
                section.add(LoadingImage(images['zoom3.png'], 'report.yasara_file'))
                p5 = Paragraph()
                p5.add(Text('images', 'zoom3'))
                section.add(p5)

        return section
