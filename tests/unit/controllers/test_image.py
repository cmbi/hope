from mock import patch
from nose.tools import ok_

from hope.controllers.image import get_image_info


def test_get_image_info():

    report = {'stills':['/path/no/exista'],
              'movies': ['/complete/nonsense'],
              'mutant': 'X',
              'structure': {'id': '1XXX', 'chain': 'A'}}

    info = get_image_info(report)

    ok_(info.has_missing_images())
