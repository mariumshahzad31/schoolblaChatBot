# 🎓 Beacon Light Academy GPT Chatbot

An advanced, GPT-like AI chatbot for Beacon Light Academy that provides intelligent, conversational responses about the school.

## 🚀 Quick Start

### 1. Install Dependencies

Run this single command to install all required libraries:

```bash
pip install fastapi uvicorn pydantic streamlit requests torch transformers sentence-transformers faiss-cpu numpy accelerate safetensors
```

### 2. Start the Backend Server

**Option A: Using the batch file (Windows)**
```bash
start_backend.bat
```

**Option B: Manual command**
```bash
uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

Wait until you see: `--- SYSTEM READY ---`

### 3. Start the Frontend (in a new terminal)

**Option A: Using the batch file (Windows)**
```bash
start_frontend.bat
```

**Option B: Manual command**
```bash
streamlit run litapp.py
```

The chatbot will open in your browser automatically.

## ✨ Features

- **Advanced LLM Intelligence**: Uses TinyLlama-1.1B for fast, GPT-like responses
- **Semantic Understanding**: Understands intent variations (e.g., "describe" = "tell me about" = "information about")
- **Never Says "I Don't Know"**: Always provides helpful responses with contact information
- **Contextual Responses**: Combines multiple data sources for comprehensive answers
- **Intent Detection**: Automatically detects queries about:
  - School description
  - Benefits/advantages
  - Facilities
  - Courses/curriculum
  - Classes/levels
  - Locations/campuses
  - Contact information

## 📋 Example Queries

Try asking:
- "Describe Beacon Light Academy"
- "What are the benefits of BLA?"
- "What facilities does it offer?"
- "What courses are available?"
- "Which classes does BLA offer?"
- "Where is the school located?"

## 🔧 Technical Details

- **Backend**: FastAPI (Python)
- **Frontend**: Streamlit
- **LLM**: TinyLlama/TinyLlama-1.1B-Chat-v1.0
- **Embeddings**: all-MiniLM-L6-v2 (Sentence Transformers)
- **Search**: FAISS for fast semantic search

## 📝 Important Notes

- The backend must be running before starting the frontend
- First startup will download the LLM model (~650MB) - this is a one-time download
- The system works offline after initial setup
- If the backend is offline, the frontend will show contact information as fallback

## 🆘 Troubleshooting

**"Server is offline" error:**
- Ensure the backend is running on `http://127.0.0.1:8000`
- Check the backend terminal for any error messages
- Verify all dependencies are installed

**Model loading errors:**
- Ensure you have sufficient disk space (~2GB for all models)
- Check your internet connection for initial model download
- The system will fall back to rule-based responses if LLM fails to load

## 📞 Contact

For issues or questions about the chatbot, contact Beacon Light Academy:
- Phone: +92 21-36832016
- WhatsApp: 0334-3219836
- Website: beaconlightacademy.edu.pk

