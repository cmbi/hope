import os
from hope.report.elements import *
from flask import current_app
from hope.services.mail import mail


class ImagesSectionFactory(object):
    def __init__(self, job):
        self._job = job

    def make_section(self):
        section = Section("Images")
        carousel = Carousel()

        images = self._job.get_images()
        movies = self._job.get_movies()

        if images or movies:
            section.add(carousel)
        elif self._job.get_structure() is None and self._job.get_model() is None:
            p = Paragraph()
            p.add(String("Due to a lack of structural information, HOPE cannot generate pictures."))
            section.add(p)
        else:
            p = Paragraph()
            p.add(String("The images are missing for unknown reason. The administrator has been notified."))
            section.add(p)

            mail.send("HOPE Error Notification", current_app.config['NOTIFICATION_SENDER'],
                      [current_app.config["ADMINISTRATOR_EMAIL"]],
                      "Images are missing in job {}".format(self._job.get_id()))

        if images:
            if 'overview.png' in images:
                slide = CarouselSlide("overview")
                slide.add(LazyImage(images['overview.png'], 'report.yasara_file'))
                p1 = Paragraph()
                p1.add(Text('images', 'overview'))
                slide.add(p1)
                carousel.add(slide)

            if 'grey.png' in images:
                slide = CarouselSlide("grey")
                slide.add(LazyImage(images['grey.png'], 'report.yasara_file'))
                p2 = Paragraph()
                p2.add(Text('images', 'grey'))
                slide.add(p2)
                carousel.add(slide)

            if 'zoom.png' in images:
                slide = CarouselSlide("zoom 1")
                slide.add(LazyImage(images['zoom.png'], 'report.yasara_file'))
                p3 = Paragraph()
                p3.add(Text('images', 'zoom'))
                slide.add(p3)
                carousel.add(slide)

            if 'zoom2.png' in images:
                slide = CarouselSlide("zoom 2")
                slide.add(LazyImage(images['zoom2.png'], 'report.yasara_file'))
                p4 = Paragraph()
                p4.add(Text('images', 'zoom2'))
                slide.add(p4)
                carousel.add(slide)

            if 'zoom3.png' in images:
                slide = CarouselSlide("zoom 3")
                slide.add(LazyImage(images['zoom3.png'], 'report.yasara_file'))
                p5 = Paragraph()
                p5.add(Text('images', 'zoom3'))
                slide.add(p5)
                carousel.add(slide)

        if movies:
            if 'turning.gif' in movies:
                slide = CarouselSlide("turning")
                slide.add(LazyImage(movies['turning.gif'], 'report.yasara_file'))
                p6 = Paragraph()
                p6.add(Text('movies', 'turning'))
                slide.add(p6)
                carousel.add(slide)

            if 'morphing.gif' in movies:
                slide = CarouselSlide("morphing")
                slide.add(LazyImage(movies['morphing.gif'], 'report.yasara_file'))
                p7 = Paragraph()
                p7.add(Text('movies', 'morphing'))
                slide.add(p7)
                carousel.add(slide)

        return section
