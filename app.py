import streamlit as st
from dotenv import load_dotenv
import os

# Load environment variables first
load_dotenv()

# Import LangChain reviewer
from llm.langchain_integration import run_langchain_review


st.set_page_config(page_title="AI Code Reviewer", page_icon="🤖")

st.title("🤖 AI Agent Code Reviewer")
st.markdown("Automatic language detection powered by Groq.")

# Sidebar Settings
with st.sidebar:
    st.header("Configuration")
    lang_choice = st.selectbox(
        "Select Language",
        options=["Auto-Detect", "Python", "Java", "C", "C++", "SQL"]
    )

# Main Code Input
code_input = st.text_area("Paste your code here", height=300)

if st.button("🚀 Run Review"):
    if not code_input.strip():
        st.warning("Please enter code before running the review.")
    else:
        report = run_langchain_review(code_input)

        st.subheader("Analysis Report")
        st.markdown(report)