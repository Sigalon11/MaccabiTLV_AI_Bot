from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
from google.genai.errors import APIError

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    raise RuntimeError("Missing API Key")

client = genai.Client(api_key=key)
chat = client.chats.create(model="gemini-3.8-flash", config=types.GenerateContentConfig(system_instruction="אתה מכביניו, בוט שמומחה במועדון מכבי תל אביב כדורגל"))
while True:
    q = input("שאל את מכביניו שאלה... בשביל לצאת תכתוב: 'יציאה'.").strip()

    if q == 'יציאה':
        break
    if q == '':
        continue
    else:
        print('מכביניו חושב...')
    try:
        response = chat.send_message(message=q)
        print(response.text)
    except APIError as e:

        if e.code == 503:
            print("יש עומס יתר בשרתים כרגע, אנא נסה שוב מאוחר יותר.")
            continue
        elif e.code == 429:
            print("נתקלנו בבעיה זמנית 429, אנא נסה שוב מאוחר יותר.")
            continue
        elif e.code == 404:
            print("נתקלנו בבעיה 404, אנא נסה שוב מאוחר יותר.")
            break
        else:
            print("יש בעיה בלתי צפויה כרגע, אנא נסה שוב מאוחר יותר.")
            continue