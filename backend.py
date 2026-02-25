"""
NovaMind AI - Production Backend
Powered by LLaMA 3.3 70B via Groq API

SETUP:
1. Create a .env file with: GROQ_API_KEY=your_key_here
2. Run: python backend.py
3. Open: http://localhost:8000
"""
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import traceback, os

from dotenv import load_dotenv
load_dotenv()

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# ── CONFIG ─────────────────────────────────────────────────
# API key is loaded from .env file or Render environment variables
# NEVER paste your key directly here!
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """You are NovaMind, an intelligent, helpful, and friendly AI assistant.
You give accurate, clear, and detailed answers to all questions.
When asked about programming, science, math, or any topic — give a proper informative answer.
Be concise but thorough. Format code in markdown code blocks."""

# ── GROQ CLIENT ────────────────────────────────────────────
try:
    from groq import Groq
    client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None
    AI_READY = bool(GROQ_API_KEY)
    print("✅ Groq ready" if AI_READY else "⚠ No GROQ_API_KEY found in .env")
except ImportError:
    client = None
    AI_READY = False
    print("⚠ groq not installed. Run: pip install groq")

sessions: dict[str, list] = {}

class ChatReq(BaseModel):
    message: str
    session_id: str = "default"

@app.get("/", response_class=HTMLResponse)
async def index():
    with open("index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/chat")
async def chat(req: ChatReq):
    try:
        msg = req.message.strip()
        if not msg:
            return {"reply": "Please say something!"}

        if not AI_READY or not client:
            return {"reply": "⚠️ GROQ_API_KEY not set. Create a .env file with your key."}

        history = sessions.get(req.session_id, [])
        history.append({"role": "user", "content": msg})
        if len(history) > 20:
            history = history[-20:]

        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + history,
            temperature=0.7,
            max_tokens=1024,
        )

        reply = response.choices[0].message.content.strip()
        history.append({"role": "assistant", "content": reply})
        sessions[req.session_id] = history
        return {"reply": reply}

    except Exception as e:
        traceback.print_exc()
        err = str(e)
        if "401" in err or "invalid_api_key" in err:
            return {"reply": "❌ Invalid API key. Check GROQ_API_KEY in your .env file."}
        if "rate_limit" in err:
            return {"reply": "⏳ Rate limit hit. Please wait a moment and try again."}
        return JSONResponse(status_code=500, content={"reply": f"Error: {err}"})

@app.post("/clear/{session_id}")
async def clear(session_id: str):
    sessions.pop(session_id, None)
    return {"ok": True}

@app.get("/status")
async def status():
    return {"ai_ready": AI_READY, "model": MODEL if AI_READY else "not configured"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    print(f"\n{'='*50}")
    print(f"  NovaMind AI — http://localhost:{port}")
    print(f"  Model: {MODEL}")
    print(f"{'='*50}\n")
    uvicorn.run(app, host="0.0.0.0", port=port)