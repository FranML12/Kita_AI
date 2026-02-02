import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def gemini_response(prompt):
    return client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    ).text
