import joblib
import pandas as pd
from config import FEATURE_COLUMNS

pipeline = joblib.load("/home/divyanshu-singh/PycharmProjects/PythonProject/data_science_journey/SentinelAI/models/severity_pipeline.pkl")


def predict_severity(feature_vector):

    input_df = pd.DataFrame(
        [feature_vector],
        columns=FEATURE_COLUMNS
    )

    prediction = pipeline.predict(input_df)[0]

    probabilities = pipeline.predict_proba(input_df)[0]

    confidence = max(probabilities)

    return {
        "severity": prediction,
        "confidence": round(float(confidence), 2)
    }