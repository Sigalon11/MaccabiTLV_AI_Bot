from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    raise RuntimeError("Missing API Key")

client = genai.Client(api_key=key)

response= client.models.generate_content(model="gemini-3.8-flash" ,contents="מתי הוקם מועדון מכבי תל אביב?" , config=types.GenerateContentConfig(system_instruction="אתה בוט שמומחה במועדון מכבי תל אביב כדורגל"))

print(response.text)