from pathlib import Path

import joblib
import pandas as pd

from config import FEATURE_COLUMNS


# ============================================================
# MODEL PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = BASE_DIR / "models" / "severity_pipeline.pkl"

pipeline = joblib.load(MODEL_PATH)


# ============================================================
# PREDICTION
# ============================================================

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