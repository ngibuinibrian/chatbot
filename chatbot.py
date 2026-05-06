import os
from dotenv import load_dotenv
from google.genai import genai

load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")

model=genai.GenerativeModel("models/gemini-1.5-pro", api_key=google_api_key)

def generate_response(prompt):