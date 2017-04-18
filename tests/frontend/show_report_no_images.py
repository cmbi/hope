import os
import sys
import logging
import datetime

from mock import patch

root_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
sys.path.append(root_path)

from hope.factory import create_app as real_create_app

from hope.default_settings import MONGODB_URI

_log = logging.getLogger(__name__)


@patch('hope.storage.storage.aggregate')
@patch('hope.storage.storage.connect')
@patch('hope.storage.storage.find')
@patch('hope.storage.storage.find_one')
@patch('hope.controllers.report.get_status')
@patch('hope.factory.create_app')
def show_report_no_images(mock_create_app,
                          mock_get_status,
                          mock_storage_find_one,
                          mock_storage_find,
                          mock_storage_connect,
                          mock_storage_aggregate):
    """
    Shows the website with a single report in it.
    Everything in the report is done, except the images.
    """

    tasks = [
        {'name': 'blast_pdb', 'status': 'SUCCESS'},
        {'name': 'blast_swissprot_uniprot', 'status': 'SUCCESS'},
        {'name': 'get_reprof_features', 'status': 'SUCCESS'},
        {'name': 'get_esp_features', 'status': 'SUCCESS'},
        {'name': 'get_interpro_features', 'status': 'SUCCESS'},
        {'name': 'get_pisa_features', 'status': 'SUCCESS'},
        {'name': 'get_kmad_features', 'status': 'SUCCESS'},
        {'name': 'get_structure_features', 'status': 'SUCCESS'},
        {'name': 'get_uniprot_features', 'status': 'SUCCESS'},
        {'name': 'get_hssp_features', 'status': 'SUCCESS'},
        {'name': 'create_stills', 'status': 'PENDING'},
        {'name': 'create_movies', 'status': 'PENDING'}
    ]

    sequence = {'_id': 'ffffffffffffffffffffffff',
                'residues': []}

    report = {
        '_id': 'ffffffffffffffffffffffff',
        'created_on': datetime.datetime.utcnow(),
        'sequence': "LOL",
        'mutant': 'A',
        'position': 1,
        'tasks': tasks,
        'structure': {'ac_code': '1crn'},
        'best_blast_su': {'id': 'LEL'},
        'stills': [],
        'movies': []
    }

    def do_nothing(*args):
        pass

    def fake_aggregate(collection, stages):
        if collection == 'reports':
            return [report]
        return []

    def fake_find(collection, selector):
        if collection == 'reports':
            return [report]
        elif collection == 'sequences':
            return [sequence]
        return []

    def fake_find_one(collection, selector):
        if collection == 'reports':
            return report
        elif collection == 'sequences':
            return sequence
        return None

    mock_get_status.return_value = tasks
    mock_storage_connect.side_effect = do_nothing
    mock_storage_find.side_effect = fake_find
    mock_storage_find_one.side_effect = fake_find_one
    mock_storage_aggregate.side_effect = fake_aggregate

    mock_create_app.return_value = real_create_app({'TESTING': True,
                                                    'SECRET_KEY': 'test_frontend'})

    from hope.application import app

    app.run(host="0.0.0.0", port=5000)


if __name__ == '__main__':
    show_report_no_images()
