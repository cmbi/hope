import os

from bson.objectid import ObjectId

from hope.storage import storage
from hope.models.image import ImageInfo


def get_image_info(report_id):
    report = storage.find_one('reports', ObjectId(report_id))
    info = ImageInfo()

    if 'stills' in report:
        for still in report['stills']:
            info.stills[still] = os.path.isfile(still)

    if 'movies' in report:
        for movie in report['movies']:
            info.movies[movie] = os.path.isfile(movie)

    from hope.application import celery as celery_app

    for task in report['tasks']:
        if task['name'] == "blast_pdb":
            result = celery_app.AsyncResult(task['id'])

            info.blast_result = result.get()

        elif task['name'] == "get_structure_features":
            result = celery_app.AsyncResult(task['id'])

            info.structure_result = result.get()

        elif task['name'] == "create_stills":
            result = celery_app.AsyncResult(task['id'])

            info.stills_result = result.get()

        elif task['name'] == "create_movies":
            result = celery_app.AsyncResult(task['id'])

            info.movies_result = result.get()

    return info
