from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .schemas import ChatRequest, ChatResponse
from .llmen import ask_llm

app = FastAPI(title="Beacon Light Academy GPT")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"status": "Online", "school": "Beacon Light Academy"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        if not req.message or len(req.message.strip()) < 1:
            return ChatResponse(
                reply="Hello! I'm here to help you with information about Beacon Light Academy. What would you like to know? For contact: Phone: +92 21-36832016, WhatsApp: 0334-3219836, Website: beaconlightacademy.edu.pk"
            )
        reply = ask_llm(req.message.strip())
        
        # Ensure we always return a valid response
        if not reply or len(reply.strip()) < 5:
            reply = f"I'm here to help you with Beacon Light Academy. For detailed information, please contact us at Phone: +92 21-36832016, WhatsApp: 0334-3219836, Website: beaconlightacademy.edu.pk"
        
        return ChatResponse(reply=reply)
    except Exception as exc:
        # Return a helpful error message instead of failing
        error_reply = f"I encountered an issue processing your request. However, I can still help! Beacon Light Academy contact: Phone: +92 21-36832016, WhatsApp: 0334-3219836, Website: beaconlightacademy.edu.pk. Please try rephrasing your question."
        return ChatResponse(reply=error_reply)