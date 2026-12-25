from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
from google.genai.errors import APIError
from settings import MODEL_NAME , EXIT_WORD , GUIDELINES

def create_client():
    load_dotenv()
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("Missing API Key")
    client = genai.Client(api_key=key)
    return client



def API_Error_Handler(e):
    #True = continue, False = break
    if e.code == 503:
        print("יש עומס יתר בשרתים כרגע, אנא נסה שוב מאוחר יותר.")
        return True

    elif e.code == 429:
        print("נתקלנו בבעיה זמנית 429, אנא נסה שוב מאוחר יותר.")
        return True

    elif e.code == 404:
        print("נתקלנו בבעיה 404, אנא נסה שוב מאוחר יותר.")
        return False

    else:
        print("יש בעיה בלתי צפויה כרגע, אנא נסה שוב מאוחר יותר.")
        return True



def main():
    client = create_client()
    chat = client.chats.create(model=MODEL_NAME,config=types.GenerateContentConfig(system_instruction=GUIDELINES))

    while True:
        q = input("שאל את מכביניו שאלה... בשביל לצאת תכתוב: 'יציאה'.").strip()

        if q == EXIT_WORD:
            break
        if q == '':
            continue
        else:
            print('מכביניו חושב...')
            try:
                response = chat.send_message(message=q)
                print(response.text)
            except APIError as e:
                should_continue = API_Error_Handler(e)
                if should_continue:
                    continue
                else:
                    break

if __name__ == '__main__':
    main()