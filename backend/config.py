import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

MODEL_FOLDER = os.path.join(BASE_DIR, "models")

SECRET_KEY = "PolicyLens_AI_2026"

ALLOWED_EXTENSIONS = {

    "txt",

    "md",

    "pdf"

}

MAX_CONTENT_LENGTH = 25 * 1024 * 1024

SIMILARITY_THRESHOLD = 0.80

STALE_YEARS = 3