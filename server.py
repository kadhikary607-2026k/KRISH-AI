import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from google import genai

app = FastAPI(title="Krish AI Unified Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# আপনার Gemini API Key এখানে বসান
GEMINI_KEY = os.getenv("GEMINI_API_KEY", "AQ.Ab8RN6I9XTgnW5ESHhOTIZP6tpurgGrw0TnMh98kkD4InZ7cIw")

class ChatRequest(BaseModel):
    prompt: str
    model: str

# বর্তমান ফোল্ডার থেকেই সরাসরি index.html খুঁজে বের করবে
BASE_DIR = Path(__file__).resolve().parent

@app.get("/", response_class=HTMLResponse)
async def serve_website():
    html_file = BASE_DIR / "index.html"
    if not html_file.exists():
        # ফোল্ডারে কী কী ফাইল আছে তা স্ক্রিনে দেখিয়ে দেবে
        files = [f.name for f in BASE_DIR.iterdir()]
        return f"<h2>Error: index.html paoa jayni!</h2><p>Apnar folder-e ei file-gulo ache: {files}</p>"
    return html_file.read_text(encoding="utf-8")

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    try:
        if GEMINI_KEY == "YOUR_GEMINI_KEY" or not GEMINI_KEY.strip():
            return {"reply": "⚠️ `server.py` ফাইলে `AQ.Ab8RN6I9XTgnW5ESHhOTIZP6tpurgGrw0TnMh98kkD4InZ7cIw`-এর জায়গায় আপনার আসল Google Gemini API Key বসিয়ে সেভ করুন!"}

        client = genai.Client(api_key=GEMINI_KEY)
        res = client.models.generate_content(
            model="gemini-2.5-pro",
            contents=req.prompt
        )
        return {"reply": res.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))