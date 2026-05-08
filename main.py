import os
from dotenv import load_dotenv
from groq import Groq
from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles



load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

conversation_history = []

class Message(BaseModel):
    text: str

def chat(prompt):
    conversation_history.append({"role": "user", "content": prompt})
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history
    )
    reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": reply})
    return reply

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/chat")
def chat_endpoint(message: Message):
    reply = chat(message.text)
    return {"reply": reply}