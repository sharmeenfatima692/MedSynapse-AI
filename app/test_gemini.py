
from google import genai
from app.config import GEMINI_API_KEY, GEMINI_MODEL

# Connect to Gemini
client = genai.Client(api_key=GEMINI_API_KEY)

print("Connecting to Gemini API...")

try:
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents="Reply with exactly: MedSynapse AI connection successful!"
    )

    print("\nSUCCESS!")
    print(response.text)

except Exception as error:
    print("\nConnection failed.")
    print(type(error).__name__, str(error))
