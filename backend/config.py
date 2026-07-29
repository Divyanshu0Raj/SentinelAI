from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

FEATURE_COLUMNS = [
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
