
from google import genai
from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

print("Available Gemini text models:\n")

try:
    for model in client.models.list():
        name = model.name or ""
        actions = model.supported_actions or []

        if "gemini" in name.lower() and "generateContent" in actions:
            print(name)

except Exception as error:
    print(type(error).__name__, str(error))

finally:
    client.close()
