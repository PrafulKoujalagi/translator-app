from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from googletrans import Translator

app = FastAPI()

# Allow CORS for your frontend (Vite/React, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to ["http://localhost:8081"] for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

translator = Translator()

# Model for translation request
class TranslationRequest(BaseModel):
    text: str
    target_lang: str

# Root test route
@app.get("/")
def read_root():
    return {"message": "Translator API is running"}

# Translation route
@app.post("/translate")
def translate(request: TranslationRequest):
    result = translator.translate(request.text, dest=request.target_lang)
    return {"translated_text": result.text}
