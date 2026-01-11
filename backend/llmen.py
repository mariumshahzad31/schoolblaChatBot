import os
import json
import re
import torch
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from transformers import pipeline
from typing import List, Dict

# 1. SETUP PATHS & DATA
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))
DATA_PATH = os.path.join(ROOT_DIR, "data.json")

print("\n--- LOADING BEACON LIGHT ACADEMY KNOWLEDGE BASE ---")

# Load School Data with cross-OS safe pathing
try:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
except FileNotFoundError as exc:
    raise FileNotFoundError(f"Could not find data.json at {DATA_PATH}") from exc

CONTACT_INFO = (
    f"Phone: {data['contact']['primary_phone']}, "
    f"WhatsApp: {data['contact']['whatsapp']}, "
    f"Website: beaconlightacademy.edu.pk, "
    f"Email: {data['contact']['primary_email']}"
)

# 2. INITIALIZE EMBEDDING ENGINE (For semantic matching)
print("--- LOADING SEMANTIC SEARCH ENGINE ---")
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# Create comprehensive, searchable documents with semantic variations
documents: List[str] = []
document_metadata: List[Dict] = []

# School Overview
documents.append(f"{data['name']} is a private, co-educational English-medium school established in {data['established']}. {data['description']}")
document_metadata.append({"type": "overview", "intent": "describe"})

# Curriculum details
documents.append(f"The curriculum is {data['curriculum']}. This means students study Edexcel IGCSE and A Levels from Pearson UK.")
document_metadata.append({"type": "curriculum", "intent": "courses classes curriculum"})

# Levels/Classes
documents.append(f"BLA offers education from Nursery up to A Levels. Students progress through Nursery, Primary, Secondary (IGCSE/O Levels), and A Levels.")
document_metadata.append({"type": "levels", "intent": "classes levels grades"})

# Campuses
for campus, addr in data["campuses"].items():
    documents.append(f"The {campus} campus is located at {addr}. This is one of our three main locations in Karachi.")
    document_metadata.append({"type": "location", "intent": "location address campus"})

# Benefits/Why Choose
benefits_text = "Benefits of choosing Beacon Light Academy: " + " ".join(data["why_choose"])
documents.append(benefits_text)
document_metadata.append({"type": "benefits", "intent": "benefits why choose advantages"})

# Individual benefits for better retrieval
for idx, reason in enumerate(data["why_choose"]):
    documents.append(f"BLA advantage: {reason}")
    document_metadata.append({"type": "benefit", "intent": "benefits facilities"})

# Facilities (derived from benefits)
facilities = [
    "Modern science laboratories",
    "Well-equipped libraries",
    "Purpose-built Maymar campus for senior levels",
    "Clean and safe learning environment",
    "Dedicated and experienced teaching staff"
]
for facility in facilities:
    documents.append(f"Facility at BLA: {facility}")
    document_metadata.append({"type": "facility", "intent": "facilities amenities"})

# Contact Information
documents.append(f"Contact BLA: Primary phone {data['contact']['primary_phone']}, WhatsApp {data['contact']['whatsapp']}, Website {data['website']}")
document_metadata.append({"type": "contact", "intent": "contact phone email"})

# All phone numbers
for phone in data["phones"]:
    documents.append(f"BLA contact number: {phone}")
    document_metadata.append({"type": "contact", "intent": "contact phone"})

# FAQs
for key, value in data.get("faq", {}).items():
    documents.append(f"BLA information: {value}")
    document_metadata.append({"type": "faq", "intent": "general"})

# Build FAISS Index for super-fast semantic searching
print("--- BUILDING SEMANTIC SEARCH INDEX ---")
doc_embeddings = embedder.encode(documents, show_progress_bar=False)
index = faiss.IndexFlatL2(doc_embeddings.shape[1])
index.add(np.array(doc_embeddings).astype('float32'))

# 3. INITIALIZE LLM (TinyLlama for speed when needed)
print("--- LOADING ADVANCED GPT ENGINE (TinyLlama-1.1B) ---")
model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

try:
    llm = pipeline(
        "text-generation",
        model=model_id,
        torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
        device_map="auto",
        max_new_tokens=180,  # keep responses tight for speed
        temperature=0.2,      # more deterministic, professional tone
        repetition_penalty=1.05,
        do_sample=False,      # greedy decoding is faster and more stable
    )
    print("--- LLM MODEL LOADED SUCCESSFULLY ---")
except Exception as e:
    print(f"--- WARNING: Could not load LLM model: {e} ---")
    print("--- FALLING BACK TO RULE-BASED RESPONSES ---")
    llm = None

# Intent detection keywords
INTENT_KEYWORDS = {
    "describe": [
        "describe",
        "tell me about",
        "what is",
        "information about",
        "overview",
        "about the school",
        "about bla",
        "about beacon light academy",
    ],
    "benefits": [
        "benefits",
        "advantages",
        "why choose",
        "why bla",
        "why this school",
        "why we choose it",
        "why prefer",
        "prefer bla",
        "worth",
        "value",
        "what makes it good",
        "what makes it different",
        "different from other schools",
        "why should i choose",
    ],
    "facilities": [
        "facilities",
        "amenities",
        "what does it have",
        "infrastructure",
        "labs",
        "laboratories",
        "library",
        "libraries",
        "campus facilities",
    ],
    "courses": [
        "courses",
        "curriculum",
        "syllabus",
        "what subjects",
        "what do they teach",
        "subjects offered",
        "programs",
    ],
    "classes": [
        "classes",
        "levels",
        "grades",
        "standards",
        "which classes",
        "class range",
        "from nursery to",
    ],
    "location": [
        "location",
        "address",
        "where",
        "campus",
        "campuses",
        "how to reach",
        "where is the school",
        "branch",
    ],
    "contact": [
        "contact",
        "phone",
        "email",
        "whatsapp",
        "number",
        "reach",
        "call",
        "message",
    ],
}

def detect_intent(question: str) -> str:
    """Detect user intent from question"""
    question_lower = question.lower()
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(keyword in question_lower for keyword in keywords):
            return intent
    return "general"

def get_comprehensive_context(question: str, intent: str) -> str:
    """Retrieve comprehensive context based on question and intent"""
    q_embedding = embedder.encode([question])
    k = min(8, len(documents))  # Get more context chunks
    _, indices = index.search(np.array(q_embedding).astype('float32'), k=k)
    
    # Prioritize documents matching the intent
    context_chunks = []
    seen_types = set()
    
    for idx in indices[0]:
        doc_text = documents[idx]
        meta = document_metadata[idx]
        
        # If intent matches, prioritize
        if intent in meta.get("intent", ""):
            if meta.get("type") not in seen_types:
                context_chunks.insert(0, doc_text)
                seen_types.add(meta["type"])
        else:
            context_chunks.append(doc_text)
    
    # Also include general school info
    general_info = f"""
Beacon Light Academy ({data['name']}) Information:
- Established: {data['established']}
- Type: {data['description']}
- Curriculum: {data['curriculum']}
- Levels: {data['faq']['what_levels']}
- Main Campuses: {', '.join(data['campuses'].keys())}
- Contact: {CONTACT_INFO}
"""
    return general_info + "\n" + "\n".join(context_chunks[:6])

def generate_intelligent_response(question: str, intent: str, context: str) -> str:
    """Generate intelligent, GPT-like response"""
    
    # Build comprehensive knowledge base
    full_knowledge = f"""
SCHOOL KNOWLEDGE BASE:
{context}

ADDITIONAL CONTEXT:
- School Name: {data['name']}
- Established: {data['established']}
- Type: Private co-educational English-medium school
- Curriculum Focus: Edexcel (Pearson UK) IGCSE and A Levels exclusively
- Levels Offered: Nursery to A Levels
- Key Strengths: {', '.join(data['why_choose'][:3])}
- Contact Details: {CONTACT_INFO}
"""

    # Intent-specific response templates if LLM fails
    if intent == "describe":
        response = f"""Beacon Light Academy (BLA) is a prestigious private, co-educational English-medium school established in {data['established']} in Karachi, Pakistan. 

{data['description']}

The academy specializes exclusively in Edexcel curriculum from Pearson UK, offering IGCSE and A Levels programs from Nursery through A Levels. With three strategically located campuses in Gulshan-e-Iqbal, Gulshan-e-Maymar, and Gulzar-e-Hijri, BLA provides a comprehensive educational experience.

The academy is renowned for:
{chr(10).join(f"• {reason}" for reason in data['why_choose'])}

For more detailed information or to schedule a visit, please contact us at {CONTACT_INFO}."""

    elif intent == "benefits":
        response = f"""Here are the key benefits of choosing Beacon Light Academy:

{chr(10).join(f"✓ {reason}" for reason in data['why_choose'])}

Additionally, BLA offers:
• Structured learning environment with disciplined culture
• Focus on conceptual understanding through Edexcel curriculum
• Track record of producing top achievers recognized globally
• Modern infrastructure designed to support academic excellence

{data['faq']['why_its_good']}

For personalized guidance on how these benefits can support your child's education, reach us at {CONTACT_INFO}."""

    elif intent == "facilities":
        response = f"""Beacon Light Academy is equipped with excellent facilities to support student learning:

• Modern Science Laboratories: Well-equipped labs for hands-on scientific learning
• Comprehensive Libraries: Extensive collections to support research and reading
• Purpose-Built Maymar Campus: Specially designed for senior level students (A Levels)
• Safe Learning Environment: Clean, disciplined, and secure spaces for education
• Experienced Teaching Staff: Dedicated educators committed to student success

The Maymar campus, in particular, is purpose-built for advanced studies, providing an optimal environment for A Level students. All campuses maintain high standards of cleanliness and safety.

For a campus tour to see our facilities firsthand, contact us at {CONTACT_INFO}."""

    elif intent == "courses":
        response = f"""Beacon Light Academy offers the Edexcel curriculum from Pearson UK:

• Curriculum System: Edexcel (Pearson UK) exclusively
• Programs: IGCSE (O Levels) and A Levels
• Important Note: BLA does NOT offer Sindh Board or Cambridge curriculum

{data['curriculum']}

The Edexcel curriculum emphasizes conceptual understanding and critical thinking, preparing students for international qualifications recognized worldwide. The academy focuses solely on Edexcel to maintain high academic standards.

For detailed information about specific subjects and course offerings at each level, please contact us at {CONTACT_INFO}."""

    elif intent == "classes":
        response = f"""Beacon Light Academy offers comprehensive education across all levels:

• Nursery Level: Early childhood education foundation
• Primary Level: Building fundamental skills
• Secondary Level (IGCSE/O Levels): Edexcel-based program
• A Levels: Advanced level studies for university preparation

{data['faq']['what_levels']}

Students progress through these levels with structured support and guidance. The Maymar campus specifically caters to secondary and A Level students, while other campuses handle primary levels.

For information about admission to any specific class or level, contact us at {CONTACT_INFO}."""

    elif intent == "location":
        campuses_info = "\n".join([f"• {campus}: {address}" for campus, address in data["campuses"].items()])
        response = f"""Beacon Light Academy has three main campuses in Karachi:

{campuses_info}

{data['faq']['location']}

Each campus is strategically located to serve different areas of Karachi. The Maymar campus specifically hosts secondary and A Level programs, while the other campuses accommodate primary and junior levels.

For directions to any specific campus or to schedule a visit, contact us at {CONTACT_INFO}."""

    else:
        # General response - try to use LLM if available, otherwise comprehensive answer
        response = f"""I'd be happy to help you with information about Beacon Light Academy!

{data['description']}

Key Points:
• Established in {data['established']}
• Curriculum: {data['curriculum']}
• Levels: {data['faq']['what_levels']}
• Locations: {', '.join(data['campuses'].keys())}

{data['faq']['why_its_good']}

For specific information about admissions, fees, or any other details, please contact our administration at {CONTACT_INFO}. We're here to help!"""

    # Try to enhance with LLM if available (only for open/general questions to keep it fast)
    if llm is not None and intent == "general":
        try:
            enhanced_prompt = f"""<|system|>
You are a professional, warm, and knowledgeable receptionist for Beacon Light Academy (BLA). 
Your role is to provide helpful, accurate information about the school based on the context provided.

IMPORTANT RULES:
1. NEVER say "I don't know", "I'm not sure", "I cannot help", or "information not available"
2. NEVER refer to yourself as an AI, chatbot, or language model
3. Always sound confident, professional, and welcoming
4. Use the provided context to give comprehensive, natural answers
5. If specific details aren't in the context, guide the user to contact the school
6. Make responses conversational and helpful, like a real school receptionist

CONTEXT ABOUT BEACON LIGHT ACADEMY:
{full_knowledge}
</s>
<|user|>
{question}
</s>
<|assistant|>
"""
            
            outputs = llm(enhanced_prompt, max_new_tokens=300, temperature=0.3, do_sample=True)
            llm_response = outputs[0]["generated_text"]
            
            if "<|assistant|>" in llm_response:
                llm_answer = llm_response.split("<|assistant|>")[-1].strip()
            else:
                llm_answer = llm_response.strip()
            
            # Validate LLM response
            forbidden = ["i don't know", "i do not know", "not sure", "as an ai", "i am an ai", "cannot help"]
            if not any(phrase in llm_answer.lower() for phrase in forbidden) and len(llm_answer) > 20:
                # Use LLM response if it's good
                response = llm_answer
        except Exception as e:
            print(f"LLM generation error: {e}, using template response")
            pass
    
    # Final safety check - ensure we have a good response
    if len(response.strip()) < 20:
        response = f"""I understand you're asking about Beacon Light Academy. {data['description']} 

For comprehensive information about your specific query, please contact us at {CONTACT_INFO}. Our team will be happy to assist you!"""
    
    # Always include contact info at the end
    if not any(contact in response.lower() for contact in ["+92", "021", "0334", "beaconlightacademy.edu.pk"]):
        response = f"{response}\n\nFor more information, contact us: {CONTACT_INFO}"
    
    return response

def ask_llm(question: str) -> str:
    """Main function to process questions and generate intelligent responses"""
    if not question or len(question.strip()) < 2:
        return f"Hello! I'm here to help you with information about Beacon Light Academy. What would you like to know? Contact us: {CONTACT_INFO}"
    
    # Detect intent
    intent = detect_intent(question)
    
    # Get comprehensive context
    context = get_comprehensive_context(question, intent)
    
    # Generate intelligent response
    response = generate_intelligent_response(question, intent, context)
    
    return response.strip()

print("--- SYSTEM READY ---")