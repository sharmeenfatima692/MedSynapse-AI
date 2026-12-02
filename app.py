
import streamlit as st
from app.api.chat import chat_with_medical_ai

def detect_emergency(question):
    text = question.lower()

    emergency_phrases = [
        "severe chest pain",
        "chest pain and difficulty breathing",
        "difficulty breathing",
        "can't breathe",
        "cannot breathe",
        "shortness of breath",
        "face drooping",
        "sudden weakness on one side",
        "slurred speech",
        "throat swelling",
        "severe allergic reaction",
        "anaphylaxis"
    ]

    current_symptoms = [
        "i am experiencing",
        "i have",
        "i am having",
        "someone is experiencing",
        "my symptoms",
        "right now",
        "what should i do"
    ]

    has_emergency = any(
        phrase in text for phrase in emergency_phrases
    )

    is_current = any(
        phrase in text for phrase in current_symptoms
    )

    return has_emergency and is_current


def emergency_response():
    return """
    🚨 **POTENTIAL MEDICAL EMERGENCY**

    Your symptoms may indicate a serious medical emergency.

    - Call 112 in India immediately.
    - Seek emergency medical care now.
    - Do not drive yourself.
    - Follow the emergency dispatcher's instructions.

    Do not wait for an AI response or online advice.
    """


# Page configuration
st.set_page_config(
    page_title="MedSynapse AI",
    page_icon="🩺",
    layout="wide"
)


# Soft Ivory & Muted Red Theme
st.markdown("""
<style>
    /* Main App Background */
    .stApp {
        background-color: #FAF8F6;
        color: #292524;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #F1ECE8;
    }

    [data-testid="stSidebar"] * {
        color: #292524 !important;
    }

    /* Main Content */
    .main .block-container {
        max-width: 1100px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3, p, label {
        color: #292524;
    }

    /* Chat Messages */
    div[data-testid="stChatMessage"] {
        background-color: #FFFFFF;
        border: 1px solid #E7DFDA;
        border-radius: 14px;
        padding: 14px;
    }

    div[data-testid="stChatMessage"] p {
        color: #292524 !important;
    }
/* Fix Chat Answer Text Visibility */
div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] * {
    color: #292524 !important;
}
    /* Disclaimer - White Background, Muted Red Text */
    div[data-testid="stAlert"],
    div[data-testid="stAlert"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #E7DFDA !important;
        border-radius: 12px;
    }

    div[data-testid="stAlert"] p {
        color: #8F2635 !important;
    }

    /* Chat Input - White Background, Muted Red Text */
    div[data-testid="stChatInput"],
    div[data-testid="stChatInput"] > div,
    div[data-testid="stChatInput"] form {
        background-color: #FFFFFF !important;
        border-radius: 14px;
    }

    div[data-testid="stChatInput"] textarea {
        background-color: #FFFFFF !important;
        color: #8F2635 !important;
        -webkit-text-fill-color: #8F2635 !important;
    }

    div[data-testid="stChatInput"] textarea::placeholder {
        color: #8F2635 !important;
        -webkit-text-fill-color: #8F2635 !important;
        opacity: 1 !important;
    }

    /* Bottom Area */
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div {
        background-color: #FAF8F6 !important;
    }

    /* Buttons */
    div.stButton > button {
        background-color: #8F2635 !important;
        color: #FFFFFF !important;
        border: none;
        border-radius: 10px;
        font-weight: 600;
    }

    div.stButton > button:hover {
        background-color: #74202C !important;
        color: #FFFFFF !important;
    }

    /* Links */
    a {
        color: #8F2635 !important;
    }

    /* Top Header */
    [data-testid="stHeader"] {
        background-color: #FAF8F6 !important;
    }
</style>
""", unsafe_allow_html=True)






# Professional App Header
st.markdown("""
<div style="
    background: linear-gradient(120deg, #8F2635, #B23A48);
    padding: 28px;
    border-radius: 18px;
    margin-bottom: 22px;
">
    <h1 style="color: white; margin-bottom: 8px;">
        🩺 MedSynapse AI
    </h1>
    <p style="color: #D5E9F2; font-size: 17px; margin: 0;">
        AI-Powered Medical Information Assistant
    </p>
    <p style="color: #B9D7E5; font-size: 13px; margin-top: 10px;">
        Document-Based Medical Knowledge • Powered by Gemini
    </p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Ask questions and explore information "
    "from your uploaded medical documents."
)


st.warning(
    "This chatbot provides informational support only. "
    "It is not a substitute for professional medical advice."
)
# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []
# Sidebar
with st.sidebar:

    st.markdown("# 🩺 MedSynapse AI")
    st.caption("AI-Powered Medical Assistant")

    st.divider()

    st.markdown("### About Project")
    st.write(
        "MedSynapse AI uses Retrieval-Augmented Generation "
        "(RAG) to answer questions using uploaded medical documents."
    )

    st.divider()

    st.markdown("### Technology Stack")
    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Gemini API")
    st.write("• ChromaDB")
    st.write("• Sentence Transformers")

    st.divider()

    st.markdown("### Chat Controls")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.divider()

st.markdown("### Developed by")
st.markdown("## Sharmeen Fatima")
st.markdown("**AI & Machine Learning Developer**")
st.caption("Building intelligent, document-driven healthcare solutions.")



# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
question = st.chat_input("Ask your medical question...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing medical information..."):
            
            try:
                if detect_emergency(question):
                    answer = emergency_response()
                else:
                    answer = chat_with_medical_ai(question)

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
