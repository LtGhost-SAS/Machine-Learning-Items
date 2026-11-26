import os
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

conversations = []

def chat(user_message):

    conversations.append({
        "role": "user",
        "parts": [{"text": user_message}]
    })

    try:
        response = client.models.generate_content(
            model="gemini-3.7-flash",
            contents=conversations
        )

        reply = response.text

        conversations.append({
            "role": "model",
            "parts": [{"text": reply}]
        })

        return reply

    except Exception as e:
        return f"Something went wrong: {e}"



mesg = input("You : ")
print(chat(mesg))