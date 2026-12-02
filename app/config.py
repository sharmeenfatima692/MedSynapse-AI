
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Gemini API configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Validate API key
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. "
        "Please check your .env file."
    )

# Application settings
APP_NAME = "MedSynapse AI"
APP_VERSION = "1.0.0"

# Model configuration
GEMINI_MODEL = "gemini-3.5-flash-lite"