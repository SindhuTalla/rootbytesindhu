
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: Gemini API key not found.")
    raise SystemExit(1)

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Send a small test prompt
print("Connecting to Gemini...")

response = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Reply with exactly: AI Recon Analyst connection successful."
    store=False
)

print("\nGemini response:")
print(response.output_text)
