from bson.objectid import ObjectId

from hope.storage import storage


# TODO: What should happen if there are multiple matches?
def get_feature(type_, features):
    features = filter(lambda f: f['type_'] == type_, features)

    if len(features) == 0:
        return None
    else:
        return features[0]


def get_features(type_, features):
    features = filter(lambda f: f['type_'] == type_, features)
    return features


def get_num_transmem_helices(report_id):
    s = storage.find_one('sequences', {'report_id': ObjectId(report_id),
                                       'source': 'user'})
    num = storage.find('features', {'sequence_id': s['_id'],
                                    'type_': 'TRANSMEM'}).count()
    return num
