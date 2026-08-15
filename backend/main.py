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

    image_bytes = await file.read()

    image_result = process_image(
        filename=file.filename,
        image_bytes=image_bytes
    )

    vision_result = analyze_image(
        image_result["processed_path"]
    )

    # Stop if Gemini Vision failed
    if vision_result.get("status") == "error":
        return {
            "status": "error",
            "vision_result": vision_result,
            "prediction": None
        }

    feature_vector = extract_features(
        vision_result
    )

    prediction = predict_severity(
        feature_vector
    )

    return {
        "status": "success",
        "vision_result": vision_result,
        "prediction": prediction
    }