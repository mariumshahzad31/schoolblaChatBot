import streamlit as st
import requests
import os

# -------------------- CONFIG --------------------
# Support both local and Vercel deployments
# For local development: Use http://127.0.0.1:8000/chat
# For Vercel deployment: Set environment variable API_URL or update this line
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/chat")  # Default: local development
# For Vercel: export API_URL=https://your-project.vercel.app/api/chat

st.set_page_config(
    page_title="Beacon Light Academy AI Assistant",
    layout="centered"
)

# -------------------- STYLES --------------------
st.markdown(
    """
    <style>
        .stApp {
            background-color: #f6f8fa;
        }
        .block-container {
            max-width: 850px;
            padding-top: 2rem;
        }
        h1 {
            font-weight: 600;
        }
        .subtitle {
            color: #555;
            margin-bottom: 1.5rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- HEADER --------------------
st.title("Beacon Light Academy AI Assistant")
st.markdown(
    "<div class='subtitle'>Official AI guide for curriculum, campuses, and school information</div>",
    unsafe_allow_html=True
)

# -------------------- SESSION STATE --------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Welcome to Beacon Light Academy. "
                "I can assist you with information about academics, campuses, "
                "levels offered, and contact details. How may I help you today?"
            )
        }
    ]

# -------------------- CHAT HISTORY --------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -------------------- USER INPUT --------------------
user_input = st.chat_input(
    "Ask about admissions, curriculum, campuses, or contact information"
)

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # -------------------- API REQUEST --------------------
    with st.spinner("Retrieving information..."):
        try:
            response = requests.post(
                API_URL,
                headers={
                    "Content-Type": "application/json",
                },
                json={
                    "message": user_input,
                    "history": st.session_state.messages[:-1]
                },
                timeout=30
            )

            if response.status_code == 200:
                reply = response.json().get("reply", "").strip()
                if not reply:
                    reply = (
                        "I can help with information related to Beacon Light Academy. "
                        "For direct assistance, please contact:\n\n"
                        "**Phone:** +92 21-36832016\n"
                        "**WhatsApp:** 0334-3219836\n"
                        "**Website:** https://beaconlightacademy.edu.pk/"
                    )
            elif response.status_code == 401:
                reply = (
                    "Authorization error. Please ensure the API key is correctly configured."
                )
            else:
                reply = (
                    "The service is temporarily unavailable.\n\n"
                    "**Beacon Light Academy Contact:**\n"
                    "- Phone: +92 21-36832016\n"
                    "- WhatsApp: 0334-3219836\n"
                    "- Website: https://beaconlightacademy.edu.pk/"
                )

        except requests.exceptions.ConnectionError:
            reply = (
                "Unable to connect to the AI service at the moment.\n\n"
                "**Beacon Light Academy (BLA)**\n"
                "- Established in 1986\n"
                "- English-medium, co-educational school\n"
                "- Edexcel IGCSE and A Levels only\n"
                "- Campuses in Gulshan-e-Iqbal, Gulshan-e-Maymar, and Gulzar-e-Hijri\n\n"
                "**Contact:**\n"
                "- Phone: +92 21-36832016\n"
                "- WhatsApp: 0334-3219836\n"
                "- Website: https://beaconlightacademy.edu.pk/"
            )

        except requests.RequestException:
            reply = (
                "A network issue occurred while processing your request.\n\n"
                "Please contact Beacon Light Academy directly:\n"
                "- Phone: +92 21-36832016\n"
                "- WhatsApp: 0334-3219836\n"
                "- Website: https://beaconlightacademy.edu.pk/"
            )

        except Exception:
            reply = (
                "An unexpected error occurred.\n\n"
                "For assistance, please contact Beacon Light Academy:\n"
                "- Phone: +92 21-36832016\n"
                "- WhatsApp: 0334-3219836\n"
                "- Website: https://beaconlightacademy.edu.pk/"
            )

    # -------------------- SHOW ASSISTANT RESPONSE --------------------
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )
    with st.chat_message("assistant"):
        st.markdown(reply)
