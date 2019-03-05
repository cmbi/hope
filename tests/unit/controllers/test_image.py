from mock import patch
from nose.tools import ok_

from hope.controllers.image import get_image_info


@patch('hope.storage.storage.find_one')
@patch('bson.objectid.ObjectId.__init__')
def test_get_image_info(mock_object_id, mock_find_one):

    mock_object_id.return_value = None
    mock_find_one.return_value = {'tasks': [], 'images':['/path/no/exista'],
                                                'movies': ['/complete/nonsense']}

    info = get_image_info('fake-id')

    ok_(info.has_missing_images())
