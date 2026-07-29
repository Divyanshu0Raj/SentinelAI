import json
from PIL import Image
from google import genai

# backend/Services/vision_service.py
from config import GEMINI_API_KEY

# Create Gemini client (only once)
client = genai.Client(api_key=GEMINI_API_KEY)


def analyze_image(image_path: str):
    """
    Sends an image to Gemini Vision and returns
    a Python dictionary.
    """

    try:
        # Open image
        image = Image.open(image_path)

        # Prompt
        prompt = """
You are an AI disaster analysis assistant.

Analyze this disaster image carefully.

Identify whether the image contains:

- Fire
- Smoke
- Flood
- Buildings
- Roads
- Vehicles
- People
- Trees
- Collapsed Structures

Return ONLY valid JSON.

Use exactly this format:

{
  "fire": {
    "detected": true,
    "confidence": 0.95
  },
  "smoke": {
    "detected": false,
    "confidence": 0.12
  },
  "flood": {
    "detected": false,
    "confidence": 0.01
  },
  "building": {
    "detected": true,
    "confidence": 0.98
  },
  "road": {
    "detected": true,
    "confidence": 0.85
  },
  "vehicles": {
    "detected": false,
    "confidence": 0.15
  },
  "people": {
    "detected": true,
    "confidence": 0.76
  },
  "trees": {
    "detected": false,
    "confidence": 0.20
  },
  "collapsed_structure": {
    "detected": false,
    "confidence": 0.05
  },
  "summary": "Write one short sentence describing the disaster."
}

Return only JSON.
Do not use markdown.
Do not explain anything.
"""

        # Call Gemini
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=[
                prompt,
                image
            ]
        )

        # Extract text
        text = response.text.strip()

        # Remove markdown if Gemini accidentally returns it
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        # Convert JSON string to Python dictionary
        result = json.loads(text)

        return result

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }