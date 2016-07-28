from hope.report.elements import *

class ImagesSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Images")

        images = self._job.get_images()

        print images

        if images:
            p1 = Paragraph()
            p1.add(Image(images['overview.png']))
            p1.add(Text('images', 'overview'))
            p2 = Paragraph()
            p2.add(Image(images['grey.png']))
            p2.add(Text('images', 'grey'))
            p3 = Paragraph()
            p3.add(Image(images['zoom.png']))
            p3.add(Text('images', 'zoom'))
            p4 = Paragraph()
            p4.add(Image(images['zoom2.png']))
            p4.add(Text('images', 'zoom2'))
            p5 = Paragraph()
            p5.add(Image(images['zoom3.png']))
            p5.add(Text('images', 'zoom3'))
            section.add(p1)
            section.add(p2)
            section.add(p3)
            section.add(p4)
            section.add(p5)

        return section
