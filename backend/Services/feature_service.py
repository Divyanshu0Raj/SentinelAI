FEATURES = [
    "fire",
    "smoke",
    "flood",
    "building",
    "road",
    "vehicles",
    "people",
    "trees",
    "collapsed_structure"
]


def extract_features(vision_result: dict):

    feature_vector = []

    for feature in FEATURES:

        confidence = vision_result.get(
            feature,
            {}
        ).get(
            "confidence",
            0
        )

        feature_vector.append(confidence)

    return feature_vector