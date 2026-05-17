import os
import streamlit as st
from google import genai
from PIL import Image
from gtts import gTTS
from dotenv import load_dotenv

# Base environment configuration
load_dotenv()

# 1. ADVANCED TEXT-TO-SPEECH SUBSYSTEM
def speak_text_gtts(text: str, voice_mode: str):
    try:
        lang_code = 'hi' if voice_mode == 'hi' else 'en'
        tld_code = 'co.in' if voice_mode == 'en-in' else 'com'
        
        tts = gTTS(text=text, lang=lang_code, tld=tld_code, slow=False)
        audio_file = "temp_response.mp3"
        tts.save(audio_file)
        
        st.audio(audio_file, format="audio/mp3", autoplay=True)
    except Exception as e:
        st.sidebar.error(f"Audio Subsystem Warning: {e}")

# 2. BRAND APPLICATION LOGO LOADER
def load_application_logo(logo_path: str) -> Image.Image:
    try:
        if os.path.exists(logo_path):
            return Image.open(logo_path)
    except Exception as e:
        st.error(f"Logo Loading Error: {e}")
    return None

# 3. INTERFACE CONFIGURATION & LIFECYCLE MANAGEMENT
st.set_page_config(page_title="My Mind.AI", page_icon="🧠", layout="wide")

# Target Key Injection: Directly routing your brand-new personal token
API_KEY = os.getenv("GEMINI_API_KEY")

# Strict Lifecycle Check: Client state blueprint ko refresh ya crash par maintain rakhna
if "gemini_client" not in st.session_state or st.session_state.gemini_client is None:
    try:
        st.session_state.gemini_client = genai.Client(api_key=API_KEY)
    except Exception as client_err:
        st.error(f"Backend Link Failure: {client_err}")

if "chat_sessions" not in st.session_state:
    st.session_state.chat_sessions = {}
    st.session_state.active_chat_id = None

# Thread manager to prevent 'client closed' memory block drops
def create_new_chat_thread():
    new_id = f"Chat_{len(st.session_state.chat_sessions) + 1}"
    try:
        # Re-verify client safety before spinning up a chat link
        if st.session_state.gemini_client is None:
            st.session_state.gemini_client = genai.Client(api_key=API_KEY)
            
        st.session_state.chat_sessions[new_id] = {
            "engine": st.session_state.gemini_client.chats.create(model="gemini-2.5-flash"),
            "display": [{"role": "assistant", "content": "Hello! I am My Mind.AI. Active and ready to assist you."}],
            "title": f"New Discussion Thread {len(st.session_state.chat_sessions) + 1}"
        }
        st.session_state.active_chat_id = new_id
    except Exception as thread_error:
        st.error(f"Failed to bind memory pipeline: {thread_error}")

# Build first thread if none exist natively
if not st.session_state.chat_sessions:
    create_new_chat_thread()

# 4. LUXURY DARK-MODE THEME INTERFACE DESIGN (CSS)
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0A0F1D;
        color: #E2E8F0;
    }
    [data-testid="stSidebar"] {
        background-color: #111827 !important;
        border-right: 1px solid #1F2937;
        padding-top: 10px;
    }
    input, textarea {
        background-color: #1F2937 !important;
        color: #F9FAFB !important;
        border: 1px solid #374151 !important;
        border-radius: 8px !important;
    }
    .stButton>button {
        width: 100%;
        background-color: #1E40AF !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600;
        transition: 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #3B82F6 !important;
        box-shadow: 0px 0px 10px #3B82F6;
    }
    h1 {
        color: #3B82F6 !important;
        font-family: 'Inter', sans-serif;
        font-weight: 800;
    }
    .stCaption {
        color: #9CA3AF !important;
    }
    hr {
        border-top: 1px solid #1F2937 !important;
    }
    [data-testid="stChatMessage"] {
        border-radius: 12px;
        margin-bottom: 10px;
        padding: 15px;
    }
    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: #1F2937 !important;
        border-left: 4px solid #3B82F6;
    }
    [data-testid="stChatMessage"]:nth-child(odd) {
        background-color: #111827 !important;
        border-left: 4px solid #10B981;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 5. SIDEBAR CONTROL DASHBOARD
with st.sidebar:
    st.markdown("### 🧠 My Mind.AI")
    st.markdown("<p style='color: #6B7280; font-size: 12px; margin-top:-10px;'>Workspace Navigation Dashboard</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    search_query = st.text_input("🔍 Search for chats", placeholder="Filter history...")
    
    if st.button("📝 New chat"):
        create_new_chat_thread()
        st.rerun()
        
    st.markdown("<p style='color: #4B5563; font-size: 11px; font-weight:bold; text-transform: uppercase;'>Recent Chats</p>", unsafe_allow_html=True)
    
    for chat_id, chat_data in st.session_state.chat_sessions.items():
        if search_query.lower() in chat_data["title"].lower() or search_query == "":
            button_label = f"💬 {chat_data['title']}"
            if chat_id == st.session_state.active_chat_id:
                button_label = f"👉 {chat_data['title']}"
                
            if st.button(button_label, key=chat_id):
                st.session_state.active_chat_id = chat_id
                st.rerun()
                
    st.markdown("---")
    
    st.markdown("<p style='color: #4B5563; font-size: 11px; font-weight:bold; text-transform: uppercase;'>Audio Sub-System</p>", unsafe_allow_html=True)
    voice_on = st.checkbox("Autoplay Response Sound", value=True)
    voice_mode = st.selectbox(
        "Voice Profile Configuration",
        options=['en-in', 'en', 'hi'],
        format_func=lambda x: "Indian Accent English" if x == 'en-in' else ("Global English" if x == 'en' else "Pure Hindi (Standard)")
    )

# 6. APPLICATION CONSOLE RENDERING
active_id = st.session_state.active_chat_id

if active_id and active_id in st.session_state.chat_sessions:
    current_session = st.session_state.chat_sessions[active_id]

    col1, col2 = st.columns([1, 6])
    with col1:
        logo = load_application_logo("assets/logo.png")
        if logo:
            st.image(logo, width=80)
        else:
            st.title("🧠")

    with col2:
        st.title("My Mind.AI Console")
        st.caption("Advanced LLM Deep Memory Node Engine | New Capstone")

    st.markdown("---")

    for message in current_session["display"]:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # 7. CHAT LOGIC AND PIPELINE RUNTIME
    if user_input := st.chat_input("Communicate with My Mind.AI backend..."):
        if len(current_session["display"]) == 1:
            current_session["title"] = user_input[:18] + "..." if len(user_input) > 18 else user_input
        
        with st.chat_message("user"):
            st.write(user_input)
        current_session["display"].append({"role": "user", "content": user_input})
        
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            
            try:
                # Execution command
                response = current_session["engine"].send_message(user_input)
                ai_response = response.text
                
                response_placeholder.write(ai_response)
                current_session["display"].append({"role": "assistant", "content": ai_response})
                
                if voice_on:
                    speak_text_gtts(ai_response, voice_mode=voice_mode)
                    
                st.rerun()
                    
            except Exception as e:
                if "RESOURCE_EXHAUSTED" in str(e) or "429" in str(e):
                    friendly_error = "⚠️ System is catching its breath! (Google Free Tier Quota Limit Reached). Please wait 15 seconds."
                else:
                    friendly_error = f"⚠️ Main server link issue. Error: {e}"
                
                response_placeholder.write(friendly_error)
else:
    st.info("Please create or select a chat thread from the left navigation tree dashboard.")