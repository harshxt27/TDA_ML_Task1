
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found in .env")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"

print("Using model:", MODEL_NAME)

response = client.models.generate_content(
    model=MODEL_NAME,
    contents="Say hello in one sentence."
)

print("Gemini response:", response.text)
