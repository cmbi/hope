import os
import traceback
import logging

from bson.objectid import ObjectId

from hope.storage import storage
from hope.models.image import ImageInfo


_log = logging.getLogger(__name__)


def get_image_info(report):

    info = ImageInfo()

    info.mutant = report['mutant']

    if 'stills' in report:
        for still in report['stills']:
            info.stills[still] = os.path.isfile(still)

    if 'movies' in report:
        for movie in report['movies']:
            info.movies[movie] = os.path.isfile(movie)

    if 'structure' in report:
        info.structure = report['structure']

    if 'model' in report:
        info.model = report['model']

    return info
