
import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Read Gemini API key from environment or Streamlit Cloud Secrets
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    try:
        GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        GEMINI_API_KEY = None

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env or Streamlit Secrets."
    )

APP_NAME = "MedSynapse AI"
APP_VERSION = "1.0.0"

GEMINI_MODEL = "gemini-3.5-flash-lite"
