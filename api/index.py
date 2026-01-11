"""
Vercel Serverless API Handler for Beacon Light Academy Chatbot
Optimized for serverless deployment - uses rule-based intelligent responses
Fast, lightweight, no heavy ML models required
"""
import json
import os
from typing import Dict, List

# Get data.json path - works in Vercel serverless environment
def get_data_path():
    """Get the path to data.json in serverless environment"""
    # Try multiple possible locations
    possible_paths = [
        os.path.join(os.path.dirname(__file__), "..", "data.json"),
        os.path.join(os.getcwd(), "data.json"),
        "data.json",
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    # If not found, raise with helpful message
    raise FileNotFoundError(
        f"data.json not found. Tried: {possible_paths}. "
        f"Current dir: {os.getcwd()}, __file__: {__file__}"
    )

# Load school data
try:
    DATA_PATH = get_data_path()
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        DATA = json.load(f)
except FileNotFoundError as e:
    # Fallback data if file not found (for testing)
    DATA = {
        "name": "Beacon Light Academy",
        "established": 1986,
        "description": "Beacon Light Academy (BLA) is a private, co-educational English-medium O & A Levels school in Karachi, Pakistan, offering Edexcel curriculum only.",
        "website": "https://beaconlightacademy.edu.pk/",
        "curriculum": "Edexcel (Pearson UK) for IGCSE and A Levels only. No Sindh Board, no Cambridge.",
        "campuses": {
            "Gulshan-e-Iqbal": "Block 7, E-24, Karachi.",
            "Gulshan-e-Maymar": "Sector T-2 / T-4, Karachi.",
            "Gulzar-e-Hijri": "Near Block 11, Karachi."
        },
        "contact": {
            "primary_phone": "+92 21-36832016",
            "whatsapp": "0334-3219836",
            "primary_email": "beaconlightacademy@live.com"
        },
        "phones": [
            "021-34833851 (Gulshan-e-Iqbal Primary)",
            "021-34693463 (Gulzar-e-Hijri)",
            "021-36832016 (Maymar Secondary + A Levels)",
            "021-36832017 (Maymar Junior)"
        ],
        "why_choose": [
            "Recognized Edexcel O & A Levels institution.",
            "Strong track record of high achievers (Top in World, Asia, Pakistan).",
            "Modern labs, libraries and dedicated teachers.",
            "Clean, safe environment with disciplined culture.",
            "Purpose-built Maymar campus for senior levels."
        ],
        "faq": {
            "what_curriculum": "Beacon Light Academy only offers Edexcel-based IGCSE & A Levels. It is NOT affiliated with Sindh Board or Cambridge.",
            "location": "The main campuses are in Gulshan-e-Iqbal, Gulshan-e-Maymar, and Gulzar-e-Hijri in Karachi.",
            "why_its_good": "Because of its focus on conceptual Edexcel learning, structured routines, discipline and academic achievements.",
            "what_levels": "From Nursery upto A Levels."
        }
    }

CONTACT_INFO = (
    f"Phone: {DATA['contact']['primary_phone']}, "
    f"WhatsApp: {DATA['contact']['whatsapp']}, "
    f"Website: beaconlightacademy.edu.pk, "
    f"Email: {DATA['contact']['primary_email']}"
)

# Intent detection keywords - comprehensive list
INTENT_KEYWORDS: Dict[str, List[str]] = {
    "describe": [
        "describe", "tell me about", "what is", "information about",
        "overview", "about the school", "about bla",
        "about beacon light academy", "what is bla",
    ],
    "benefits": [
        "benefits", "advantages", "why choose", "why bla",
        "why this school", "why we choose it", "why prefer",
        "prefer bla", "worth", "value", "what makes it good",
        "what makes it different", "different from other schools",
        "why should i choose", "what makes bla special",
        "why is it good", "why select", "what sets it apart",
    ],
    "facilities": [
        "facilities", "amenities", "what does it have",
        "infrastructure", "labs", "laboratories", "library",
        "libraries", "campus facilities", "what facilities",
        "equipment", "resources",
    ],
    "courses": [
        "courses", "curriculum", "syllabus", "what subjects",
        "what do they teach", "subjects offered", "programs",
        "what courses", "curriculum offered",
    ],
    "classes": [
        "classes", "levels", "grades", "standards",
        "which classes", "class range", "from nursery to",
        "what classes", "education levels",
    ],
    "location": [
        "location", "address", "where", "campus", "campuses",
        "how to reach", "where is the school", "branch",
        "branches", "where is bla located",
    ],
    "contact": [
        "contact", "phone", "email", "whatsapp", "number",
        "reach", "call", "message", "how to contact",
    ],
}

def detect_intent(question: str) -> str:
    """Detect user intent from question using keyword matching"""
    question_lower = question.lower().strip()
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(keyword in question_lower for keyword in keywords):
            return intent
    return "general"

def generate_response(question: str, intent: str) -> str:
    """Generate intelligent, GPT-like response based on intent"""
    
    if intent == "describe":
        response = f"""Beacon Light Academy (BLA) is a prestigious private, co-educational English-medium school established in {DATA['established']} in Karachi, Pakistan.

{DATA['description']}

The academy specializes exclusively in Edexcel curriculum from Pearson UK, offering IGCSE and A Levels programs from Nursery through A Levels. With three strategically located campuses in Gulshan-e-Iqbal, Gulshan-e-Maymar, and Gulzar-e-Hijri, BLA provides a comprehensive educational experience.

The academy is renowned for:
{chr(10).join(f"• {reason}" for reason in DATA['why_choose'])}

BLA has maintained a strong academic tradition for over {2024 - DATA['established']} years, focusing on excellence in Edexcel-based education and producing top achievers recognized globally.

For more detailed information or to schedule a visit, please contact us at {CONTACT_INFO}."""

    elif intent == "benefits":
        response = f"""Here are the key benefits and advantages of choosing Beacon Light Academy:

{chr(10).join(f"✓ {reason}" for reason in DATA['why_choose'])}

What Makes BLA Different from Other Schools:

• **Exclusive Edexcel Focus**: Unlike many schools, BLA focuses solely on Edexcel curriculum, ensuring deep expertise and specialization in this internationally recognized system.

• **Proven Track Record**: BLA has produced top achievers recognized at World, Asia, and Pakistan levels - a testament to the quality of education and teaching methodology.

• **Purpose-Built Infrastructure**: The Maymar campus is specifically designed for senior level students (A Levels), providing an optimal learning environment.

• **Disciplined Culture**: BLA maintains a clean, safe, and disciplined environment that fosters academic excellence and character development.

• **Experienced Faculty**: Dedicated and experienced teachers committed to student success and conceptual understanding.

{DATA['faq']['why_its_good']}

For personalized guidance on how these benefits can support your child's education, reach us at {CONTACT_INFO}."""

    elif intent == "facilities":
        response = f"""Beacon Light Academy is equipped with excellent facilities to support student learning:

• **Modern Science Laboratories**: Well-equipped labs for hands-on scientific learning and experimentation
• **Comprehensive Libraries**: Extensive collections of books and resources to support research, reading, and academic work
• **Purpose-Built Maymar Campus**: Specially designed and constructed for senior level students (A Levels), providing state-of-the-art facilities
• **Safe Learning Environment**: Clean, disciplined, and secure spaces that prioritize student safety and well-being
• **Dedicated Teaching Staff**: Experienced educators committed to student success and academic excellence
• **Modern Infrastructure**: Well-maintained classrooms and learning spaces designed for effective education

The Maymar campus, in particular, stands out as it's purpose-built for advanced studies, providing an optimal environment specifically designed for A Level students. All campuses maintain high standards of cleanliness, safety, and discipline.

For a campus tour to see our facilities firsthand, contact us at {CONTACT_INFO}."""

    elif intent == "courses":
        response = f"""Beacon Light Academy offers the Edexcel curriculum from Pearson UK:

**Curriculum System**: Edexcel (Pearson UK) exclusively
**Programs**: IGCSE (O Levels) and A Levels
**Important Note**: BLA does NOT offer Sindh Board or Cambridge curriculum

{DATA['curriculum']}

The Edexcel curriculum emphasizes:
• Conceptual understanding over rote learning
• Critical thinking and problem-solving skills
• Internationally recognized qualifications
• Preparation for global university admissions

The academy focuses solely on Edexcel to maintain high academic standards and deep expertise in this educational system, rather than spreading resources across multiple curricula.

For detailed information about specific subjects and course offerings at each level, please contact us at {CONTACT_INFO}."""

    elif intent == "classes":
        response = f"""Beacon Light Academy offers comprehensive education across all levels:

• **Nursery Level**: Early childhood education foundation, nurturing young minds
• **Primary Level**: Building fundamental skills and knowledge base
• **Secondary Level (IGCSE/O Levels)**: Edexcel-based program preparing students for advanced studies
• **A Levels**: Advanced level studies for university preparation and global recognition

{DATA['faq']['what_levels']}

Students progress through these levels with structured support and guidance. The Maymar campus specifically caters to secondary and A Level students, while other campuses accommodate primary and junior levels, ensuring age-appropriate learning environments.

Each level is designed to build upon the previous one, creating a seamless educational journey from early childhood through university preparation.

For information about admission to any specific class or level, contact us at {CONTACT_INFO}."""

    elif intent == "location":
        campuses_info = "\n".join([f"• **{campus}**: {address}" for campus, address in DATA["campuses"].items()])
        response = f"""Beacon Light Academy has three main campuses strategically located across Karachi:

{campuses_info}

{DATA['faq']['location']}

**Campus Distribution**:
• The Maymar campus hosts secondary and A Level programs, purpose-built for senior students
• Other campuses accommodate primary and junior levels, providing age-appropriate environments

Each campus is strategically located to serve different areas of Karachi, making quality education accessible to families across the city. All campuses maintain the same high standards of education, discipline, and facilities.

For directions to any specific campus or to schedule a visit, contact us at {CONTACT_INFO}."""

    elif intent == "contact":
        phones_list = "\n".join([f"• {phone}" for phone in DATA["phones"]])
        response = f"""Here's how you can contact Beacon Light Academy:

**Primary Contact**:
• Phone: {DATA['contact']['primary_phone']}
• WhatsApp: {DATA['contact']['whatsapp']}
• Email: {DATA['contact']['primary_email']}
• Website: {DATA['website']}

**Campus-Specific Numbers**:
{phones_list}

**Email Addresses**:
• General Inquiries: {DATA['contact']['primary_email']}
• Director: {DATA.get('contact', {}).get('director_email', 'Available on request')}
• Accounts: {DATA.get('contact', {}).get('accounts_email', 'Available on request')}

**Office Hours**: Please contact during school hours for immediate assistance.

For admissions, campus tours, or any inquiries, feel free to reach out to us through any of these channels. Our team is here to help you!"""

    else:
        # General response - comprehensive and helpful
        response = f"""I'd be happy to help you with information about Beacon Light Academy!

{DATA['description']}

**Key Highlights**:
• Established in {DATA['established']} ({2024 - DATA['established']} years of excellence)
• Curriculum: {DATA['curriculum']}
• Levels: {DATA['faq']['what_levels']}
• Locations: {', '.join(DATA['campuses'].keys())} campuses in Karachi

{DATA['faq']['why_its_good']}

**Why Choose BLA**:
{chr(10).join(f"• {reason}" for reason in DATA['why_choose'][:3])}

For specific information about admissions, fees, curriculum details, or any other inquiries, please contact our administration at {CONTACT_INFO}. We're here to help and welcome your questions!"""

    return response.strip()

def ask_llm(question: str) -> str:
    """Main function to process questions and generate intelligent responses"""
    if not question or len(question.strip()) < 2:
        return f"Hello! I'm here to help you with information about Beacon Light Academy. What would you like to know? Contact us: {CONTACT_INFO}"
    
    # Detect intent
    intent = detect_intent(question)
    
    # Generate intelligent response
    response = generate_response(question, intent)
    
    # Ensure contact info is included
    if not any(contact in response.lower() for contact in ["+92", "021", "0334", "beaconlightacademy.edu.pk", "phone:", "whatsapp:"]):
        response = f"{response}\n\nFor more information, contact us: {CONTACT_INFO}"
    
    return response.strip()

class Handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        """Handle GET requests - health check"""
        if self.path == "/" or self.path == "/api" or self.path == "/api/":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            response = json.dumps({
                "status": "Online",
                "school": "Beacon Light Academy",
                "message": "Chatbot API is running"
            })
            self.wfile.write(response.encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        """Handle POST requests - chat endpoint"""
        if self.path == "/api/chat" or self.path == "/chat" or self.path == "/api":
            try:
                content_length = int(self.headers.get("Content-Length", 0))
                post_data = self.rfile.read(content_length)
                
                # Parse JSON request
                try:
                    request_data = json.loads(post_data.decode("utf-8"))
                    message = request_data.get("message", "").strip()
                except json.JSONDecodeError:
                    message = ""
                
                # Generate response
                if not message:
                    reply = f"Hello! I'm here to help you with information about Beacon Light Academy. What would you like to know? Contact us: {CONTACT_INFO}"
                else:
                    reply = ask_llm(message)
                
                # Send response
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                
                response = json.dumps({"reply": reply})
                self.wfile.write(response.encode())
                
            except Exception as e:
                # Error handling - always return valid response
                self.send_response(200)  # Return 200 even on error with helpful message
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                
                error_reply = f"I encountered an issue, but I can still help! Beacon Light Academy contact: {CONTACT_INFO}. Please try rephrasing your question."
                response = json.dumps({"reply": error_reply})
                self.wfile.write(response.encode())
        else:
            self.send_response(404)
            self.end_headers()

# Vercel serverless function handler
def handler(request):
    """Vercel serverless function handler - compatible with Vercel Python runtime"""
    method = request.get("REQUEST_METHOD", "GET")
    path = request.get("PATH_INFO", "/")
    
    # Handle CORS preflight
    if method == "OPTIONS":
        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
                "Access-Control-Allow-Headers": "Content-Type",
            },
            "body": "",
        }
    
    # Handle GET requests - health check
    if method == "GET":
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*",
            },
            "body": json.dumps({
                "status": "Online",
                "school": "Beacon Light Academy",
                "message": "Chatbot API is running"
            }),
        }
    
    # Handle POST requests - chat endpoint
    if method == "POST":
        try:
            # Get request body
            body_str = request.get("body", "{}")
            if isinstance(body_str, bytes):
                body_str = body_str.decode("utf-8")
            
            try:
                body = json.loads(body_str) if body_str else {}
            except json.JSONDecodeError:
                body = {}
            
            message = body.get("message", "").strip() if body else ""
            
            # Generate response
            if not message:
                reply = f"Hello! I'm here to help you with information about Beacon Light Academy. What would you like to know? Contact us: {CONTACT_INFO}"
            else:
                reply = ask_llm(message)
            
            return {
                "statusCode": 200,
                "headers": {
                    "Content-Type": "application/json",
                    "Access-Control-Allow-Origin": "*",
                },
                "body": json.dumps({"reply": reply}),
            }
        except Exception as e:
            # Always return valid response - never fail
            error_reply = f"I encountered an issue, but I can still help! Beacon Light Academy contact: {CONTACT_INFO}. Please try rephrasing your question or contact us directly."
            return {
                "statusCode": 200,
                "headers": {
                    "Content-Type": "application/json",
                    "Access-Control-Allow-Origin": "*",
                },
                "body": json.dumps({"reply": error_reply}),
            }
    
    # 404 for other methods
    return {
        "statusCode": 404,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
        },
        "body": json.dumps({"error": "Not found", "message": "Endpoint not found"}),
    }

