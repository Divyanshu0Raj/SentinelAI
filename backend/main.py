# backend/main.py
from fastapi import FastAPI, File, UploadFile
from Services.image_service import process_image
from Services.vision_service import analyze_image
from Services.feature_service import extract_features
from Services.ml_service import predict_severity

app = FastAPI(
    title="SentinelAI API",
    version="1.0.0"
)



@app.get("/")
def home():
    return {
        "message": "SentinelAI Backend Running"
    }

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    # Read uploaded image
    image_bytes = await file.read()

    # Save & preprocess image
    image_result = process_image(
        filename=file.filename,
        image_bytes=image_bytes
    )

    # Gemini Vision
    vision_result = analyze_image(
        image_result["processed_path"]
    )

    # Feature Extraction
    feature_vector = extract_features(
        vision_result
    )

    # ML Prediction
    prediction = predict_severity(
        feature_vector
    )

    return {
        "vision_result": vision_result,
        "prediction": prediction
    }

