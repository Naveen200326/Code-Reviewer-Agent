import os
import streamlit as st  # Fixes the NameError
from groq import Groq
from reviewers.static_reviewer import static_review
from agents.style_agent import check_python_style, format_python_code



# Initialize Groq Client
def get_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        # In Streamlit, you can also use st.secrets["GROQ_API_KEY"]
        return None
    return Groq(api_key=api_key)

SUPPORTED_LANGUAGES = ["Python", "Java", "C", "C++", "SQL"]

def ai_identify_language(code: str) -> str:
    """Uses Groq API to identify the programming language."""
    client = get_client()
    if not client:
        return "Unknown"
    
    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system", 
                    "content": "You are a code classifier. Respond with ONLY the language name: Python, Java, C, C++, or SQL. If you cannot identify it, respond 'Unknown'."
                },
                {"role": "user", "content": f"Identify this language:\n\n{code}"}
            ],
            model="meta-llama/llama-prompt-guard-2-22m",
            temperature=0,
            max_tokens=10
        )
        detected = response.choices[0].message.content.strip()
        return detected if detected in SUPPORTED_LANGUAGES else "Unknown"
    except Exception:
        return "Unknown"

def review_code(code: str, language_option: str) -> str:
    client = get_client()
    
    # 1. AI-Powered Language Detection
    language = language_option
    if language_option == "Auto-Detect":
        with st.spinner("AI is identifying language..."): # Works now with import
            language = ai_identify_language(code)
            
        if language == "Unknown":
            return "❌ AI could not identify this language. Please select it manually."

    # 2. Perform Review
    if not client:
        return "⚠️ Groq API Key missing. Showing static review:\n\n" + static_review(code, language)

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": f"You are a Senior {language} Engineer. Review this code for bugs and performance."},
                {"role": "user", "content": code}
            ],
            model="meta-llama/llama-prompt-guard-2-22m",
        )
        return f"### Detected Language: {language}\n\n" + chat_completion.choices[0].message.content
    except Exception as e:
        return f"⚠️ API Error: {str(e)}\n\n" + static_review(code, language)