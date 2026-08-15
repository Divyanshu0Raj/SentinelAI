import json
import time

from PIL import Image
from google import genai

from config import GEMINI_API_KEY


# ============================================================
# GEMINI CLIENT
# ============================================================

client = genai.Client(api_key=GEMINI_API_KEY)


# ============================================================
# CONFIGURATION
# ============================================================

PRIMARY_MODEL = "gemini-3.6-flash"

MAX_RETRIES = 3

RETRY_DELAYS = [2, 4, 8]


# ============================================================
# PROMPT
# ============================================================

PROMPT = """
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


# ============================================================
# GEMINI VISION
# ============================================================

def analyze_image(image_path: str):

    try:

        image = Image.open(image_path)

        last_error = None

        # ----------------------------------------------------
        # RETRY LOOP
        # ----------------------------------------------------

        for attempt in range(MAX_RETRIES):

            try:

                response = client.models.generate_content(
                    model=PRIMARY_MODEL,
                    contents=[
                        PROMPT,
                        image
                    ]
                )

                text = response.text.strip()

                # Remove accidental markdown fences
                text = text.replace("```json", "")
                text = text.replace("```", "")
                text = text.strip()

                result = json.loads(text)

                return result

            except Exception as e:

                last_error = e

                error_text = str(e)

                # Retry only likely transient errors
                is_transient = any(
                    code in error_text
                    for code in [
                        "503",
                        "UNAVAILABLE",
                        "429",
                        "RESOURCE_EXHAUSTED",
                        "500",
                        "502",
                        "504",
                        "DEADLINE_EXCEEDED"
                    ]
                )

                if not is_transient:

                    break

                # Last attempt → don't wait
                if attempt == MAX_RETRIES - 1:
                    break

                delay = RETRY_DELAYS[attempt]

                print(
                    f"Gemini temporary error "
                    f"(attempt {attempt + 1}/{MAX_RETRIES}). "
                    f"Retrying in {delay}s..."
                )

                time.sleep(delay)

        # ----------------------------------------------------
        # ALL RETRIES FAILED
        # ----------------------------------------------------

        return {
            "status": "error",
            "message": (
                "Gemini Vision is temporarily unavailable. "
                "Please try again in a moment."
            ),
            "details": str(last_error)
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }