"""
Vercel Serverless Function for Beacon Light Academy Chatbot
Optimized for serverless - uses rule-based intelligent responses (fast, no heavy models)
"""
import json
import os

# Load school data - handle serverless environment paths
def get_data_path():
    """Get the path to data.json in serverless environment"""
    possible_paths = [
        os.path.join(os.path.dirname(__file__), "..", "data.json"),
        os.path.join(os.getcwd(), "data.json"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data.json"),
        "data.json",
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    # Return None if not found - will use fallback data
    return None

# Load or use fallback data
DATA_PATH = get_data_path()
if DATA_PATH and os.path.exists(DATA_PATH):
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        DATA = json.load(f)
else:
    # Fallback data if file not found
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

# Intent detection - comprehensive keyword matching
INTENT_KEYWORDS = {
    "describe": ["describe", "tell me about", "what is", "information about", "overview", "about the school", "about bla"],
    "benefits": ["benefits", "advantages", "why choose", "why bla", "why this school", "why we choose it", "why prefer", "prefer bla", "worth", "value", "what makes it good", "what makes it different", "different from other schools", "why should i choose", "what makes bla special", "why is it good", "why select", "what sets it apart"],
    "facilities": ["facilities", "amenities", "what does it have", "infrastructure", "labs", "library", "libraries", "campus facilities", "what facilities", "equipment"],
    "courses": ["courses", "curriculum", "syllabus", "what subjects", "what do they teach", "subjects offered", "programs", "what courses"],
    "classes": ["classes", "levels", "grades", "standards", "which classes", "class range", "from nursery to", "what classes"],
    "location": ["location", "address", "where", "campus", "campuses", "how to reach", "where is the school", "branch", "where is bla located"],
    "contact": ["contact", "phone", "email", "whatsapp", "number", "reach", "call", "how to contact"],
}

def detect_intent(question: str) -> str:
    """Detect user intent from question"""
    q_lower = question.lower().strip()
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(keyword in q_lower for keyword in keywords):
            return intent
    return "general"

def generate_response(question: str, intent: str) -> str:
    """Generate intelligent GPT-like response"""
    
    if intent == "benefits":
        response = f"""Here are the key benefits and advantages of choosing Beacon Light Academy:

{chr(10).join(f"✓ {reason}" for reason in DATA['why_choose'])}

**What Makes BLA Different from Other Schools:**

• **Exclusive Edexcel Focus**: Unlike many schools, BLA focuses solely on Edexcel curriculum, ensuring deep expertise in this internationally recognized system rather than spreading resources across multiple curricula.

• **Proven Track Record**: BLA has produced top achievers recognized at World, Asia, and Pakistan levels - demonstrating consistent academic excellence over {2024 - DATA['established']} years.

• **Purpose-Built Infrastructure**: The Maymar campus is specifically designed for senior level students (A Levels), providing an optimal learning environment not found in generic school buildings.

• **Disciplined Culture**: BLA maintains a clean, safe, and disciplined environment that fosters both academic excellence and character development - a unique combination.

• **Experienced Faculty**: Dedicated and experienced teachers committed to conceptual understanding rather than rote learning, ensuring students truly grasp the material.

• **Modern Resources**: Well-equipped labs and libraries that support hands-on learning and research - facilities comparable to top international schools.

{DATA['faq']['why_its_good']}

This combination of exclusive curriculum focus, proven results, purpose-built facilities, disciplined environment, and experienced faculty sets Beacon Light Academy apart from other schools in Karachi.

For personalized guidance on how these benefits can support your child's education, reach us at {CONTACT_INFO}."""

    elif intent == "describe":
        response = f"""Beacon Light Academy (BLA) is a prestigious private, co-educational English-medium school established in {DATA['established']} in Karachi, Pakistan - that's over {2024 - DATA['established']} years of educational excellence.

{DATA['description']}

**Key Features:**

• **Established Legacy**: Founded in {DATA['established']}, BLA has maintained a strong academic tradition focusing on excellence in Edexcel-based education

• **Exclusive Curriculum**: Specializes exclusively in Edexcel curriculum from Pearson UK, offering IGCSE and A Levels programs - no other curricula to maintain focus and quality

• **Comprehensive Levels**: Offers complete education from Nursery through A Levels, providing continuity and progression throughout a student's educational journey

• **Strategic Locations**: Three strategically located campuses in Gulshan-e-Iqbal, Gulshan-e-Maymar, and Gulzar-e-Hijri, making quality education accessible across Karachi

**What BLA is Renowned For:**

{chr(10).join(f"• {reason}" for reason in DATA['why_choose'])}

BLA provides a comprehensive educational experience that prepares students not just for exams, but for global university admissions and beyond.

For more detailed information or to schedule a visit, please contact us at {CONTACT_INFO}."""

    elif intent == "facilities":
        response = f"""Beacon Light Academy is equipped with excellent facilities to support student learning:

• **Modern Science Laboratories**: Well-equipped labs for hands-on scientific learning and experimentation - essential for understanding scientific concepts deeply

• **Comprehensive Libraries**: Extensive collections of books and resources to support research, reading, and academic work - promoting independent learning

• **Purpose-Built Maymar Campus**: Specially designed and constructed for senior level students (A Levels), providing state-of-the-art facilities optimized for advanced studies

• **Safe Learning Environment**: Clean, disciplined, and secure spaces that prioritize student safety and well-being - creating an ideal atmosphere for learning

• **Dedicated Teaching Staff**: Experienced educators committed to student success and academic excellence - arguably the most important "facility" any school can offer

• **Modern Infrastructure**: Well-maintained classrooms and learning spaces designed for effective education - not just functional, but conducive to learning

The Maymar campus, in particular, stands out as it's purpose-built for advanced studies, providing an optimal environment specifically designed for A Level students rather than adapted from existing buildings.

All campuses maintain high standards of cleanliness, safety, and discipline - creating an environment where students can focus on learning without distractions.

For a campus tour to see our facilities firsthand, contact us at {CONTACT_INFO}."""

    elif intent == "courses":
        response = f"""Beacon Light Academy offers the Edexcel curriculum from Pearson UK:

**Curriculum System**: Edexcel (Pearson UK) exclusively  
**Programs**: IGCSE (O Levels) and A Levels  
**Important Note**: BLA does NOT offer Sindh Board or Cambridge curriculum

{DATA['curriculum']}

**Why Edexcel?**

The Edexcel curriculum emphasizes:
• **Conceptual Understanding**: Focuses on deep comprehension rather than rote memorization
• **Critical Thinking**: Develops problem-solving and analytical skills essential for higher education
• **Internationally Recognized**: Qualifications accepted by universities worldwide
• **Preparation for Global Success**: Designed to prepare students for international university admissions

The academy focuses solely on Edexcel to maintain high academic standards and deep expertise in this educational system, rather than spreading resources across multiple curricula. This exclusive focus ensures that:
- Teachers develop deep expertise in Edexcel curriculum
- Resources are optimized for this specific program
- Students receive the best possible preparation within this system

For detailed information about specific subjects and course offerings at each level, please contact us at {CONTACT_INFO}."""

    elif intent == "classes":
        response = f"""Beacon Light Academy offers comprehensive education across all levels:

• **Nursery Level**: Early childhood education foundation, nurturing young minds and building fundamental learning skills

• **Primary Level**: Building fundamental skills in core subjects, establishing strong academic foundations

• **Secondary Level (IGCSE/O Levels)**: Edexcel-based program preparing students for advanced studies, focusing on conceptual understanding

• **A Levels**: Advanced level studies for university preparation and global recognition - the final step before higher education

{DATA['faq']['what_levels']}

**Campus Distribution:**

Students progress through these levels with structured support and guidance:
- The Maymar campus specifically caters to secondary and A Level students, providing a purpose-built environment for advanced studies
- Other campuses accommodate primary and junior levels, ensuring age-appropriate learning environments
- This separation allows for specialized facilities and programs tailored to each age group

Each level is designed to build upon the previous one, creating a seamless educational journey from early childhood through university preparation. The progression is structured to ensure students are well-prepared at each stage.

For information about admission to any specific class or level, contact us at {CONTACT_INFO}."""

    elif intent == "location":
        campuses_info = "\n".join([f"• **{campus}**: {address}" for campus, address in DATA["campuses"].items()])
        response = f"""Beacon Light Academy has three main campuses strategically located across Karachi:

{campuses_info}

{DATA['faq']['location']}

**Campus Distribution:**

Each campus is strategically located to serve different areas of Karachi:
• **The Maymar campus** hosts secondary and A Level programs, purpose-built for senior students
• **Other campuses** accommodate primary and junior levels, providing age-appropriate environments for younger students

This multi-campus approach ensures:
- Quality education is accessible across Karachi
- Each campus can specialize in appropriate age groups
- Families can choose the most convenient location

All campuses maintain the same high standards of education, discipline, and facilities, ensuring consistency regardless of location.

For directions to any specific campus or to schedule a visit, contact us at {CONTACT_INFO}."""

    elif intent == "contact":
        phones_list = "\n".join([f"• {phone}" for phone in DATA["phones"]])
        response = f"""Here's how you can contact Beacon Light Academy:

**Primary Contact Information:**
• Phone: {DATA['contact']['primary_phone']}
• WhatsApp: {DATA['contact']['whatsapp']}
• Email: {DATA['contact']['primary_email']}
• Website: {DATA['website']}

**Campus-Specific Phone Numbers:**
{phones_list}

**Email Addresses:**
• General Inquiries: {DATA['contact']['primary_email']}
• Director: {DATA.get('contact', {}).get('director_email', 'Available on request')}
• Accounts: {DATA.get('contact', {}).get('accounts_email', 'Available on request')}

**Best Ways to Reach Us:**
- For admissions inquiries: Call {DATA['contact']['primary_phone']} or WhatsApp {DATA['contact']['whatsapp']}
- For general information: Email {DATA['contact']['primary_email']}
- For campus-specific questions: Use the campus-specific numbers listed above
- For detailed information: Visit our website at {DATA['website']}

**Office Hours:** Please contact during school hours for immediate assistance.

For admissions, campus tours, curriculum details, or any inquiries, feel free to reach out to us through any of these channels. Our team is here to help you!"""

    else:
        # General response
        response = f"""I'd be happy to help you with information about Beacon Light Academy!

{DATA['description']}

**Key Highlights:**
• Established in {DATA['established']} ({2024 - DATA['established']} years of excellence)
• Curriculum: {DATA['curriculum']}
• Levels: {DATA['faq']['what_levels']}
• Locations: {', '.join(DATA['campuses'].keys())} campuses in Karachi

{DATA['faq']['why_its_good']}

**Why Choose BLA:**
{chr(10).join(f"• {reason}" for reason in DATA['why_choose'][:3])}

For specific information about admissions, fees, curriculum details, campus tours, or any other inquiries, please contact our administration at {CONTACT_INFO}. We're here to help and welcome your questions!"""

    # Ensure contact info is included
    if not any(contact in response.lower() for contact in ["+92", "021", "0334", "beaconlightacademy.edu.pk", "phone:", "whatsapp:"]):
        response = f"{response}\n\nFor more information, contact us: {CONTACT_INFO}"
    
    return response.strip()

def ask_llm(question: str) -> str:
    """Main function - fast, intelligent response generation"""
    if not question or len(question.strip()) < 2:
        return f"Hello! I'm here to help you with information about Beacon Light Academy. What would you like to know? Contact us: {CONTACT_INFO}"
    
    intent = detect_intent(question)
    return generate_response(question, intent)

# Vercel serverless function handler
def handler(req):
    """Vercel Python serverless function handler"""
    method = req.get("method", "GET") or req.get("REQUEST_METHOD", "GET")
    
    # CORS headers
    cors_headers = {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
    }
    
    # Handle OPTIONS (CORS preflight)
    if method == "OPTIONS":
        return {
            "statusCode": 200,
            "headers": cors_headers,
            "body": "",
        }
    
    # Handle GET (health check)
    if method == "GET":
        return {
            "statusCode": 200,
            "headers": {
                **cors_headers,
                "Content-Type": "application/json",
            },
            "body": json.dumps({
                "status": "Online",
                "school": "Beacon Light Academy",
                "message": "Chatbot API is running"
            }),
        }
    
    # Handle POST (chat endpoint)
    if method == "POST":
        try:
            # Get request body
            body = req.get("body", "{}")
            if isinstance(body, bytes):
                body = body.decode("utf-8")
            if isinstance(body, str):
                try:
                    body = json.loads(body)
                except:
                    body = {}
            
            message = body.get("message", "").strip() if isinstance(body, dict) else ""
            
            # Generate response
            if not message:
                reply = f"Hello! I'm here to help you with information about Beacon Light Academy. What would you like to know? Contact us: {CONTACT_INFO}"
            else:
                reply = ask_llm(message)
            
            return {
                "statusCode": 200,
                "headers": {
                    **cors_headers,
                    "Content-Type": "application/json",
                },
                "body": json.dumps({"reply": reply}),
            }
        except Exception as e:
            # Always return valid response
            error_reply = f"I encountered an issue, but I can still help! Beacon Light Academy contact: {CONTACT_INFO}. Please try rephrasing your question or contact us directly."
            return {
                "statusCode": 200,
                "headers": {
                    **cors_headers,
                    "Content-Type": "application/json",
                },
                "body": json.dumps({"reply": error_reply}),
            }
    
    # 404 for other methods
    return {
        "statusCode": 404,
        "headers": {
            **cors_headers,
            "Content-Type": "application/json",
        },
        "body": json.dumps({"error": "Method not allowed"}),
    }

