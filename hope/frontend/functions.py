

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
