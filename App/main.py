from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from app.model import generate_response
from app.ocr import extract_text_from_image

app = FastAPI()

class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
def home():
    return {"message": "Chatbot API is running"}

@app.post("/chat")
async def chat(request: ChatRequest):
    response = generate_response(request.prompt)
    return {"response": response}

@app.post("/ocr")
async def ocr(file: UploadFile = File(...)):
    text = extract_text_from_image(file)
    return {"extracted_text": text}