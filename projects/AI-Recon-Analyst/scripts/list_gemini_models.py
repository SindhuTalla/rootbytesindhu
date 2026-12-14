from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

print("Fetching available Gemini models...\n")

for model in client.models.list():
    if "gemini" in model.name.lower():
        print(model.name)
