import os
from langchain_groq import ChatGroq
from groq import Groq

from reviewers.static_reviewer import static_review
from agents.style_agent import check_python_style


# -----------------------------
# Groq Client
# -----------------------------
def get_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)


SUPPORTED_LANGUAGES = ["Python", "Java", "C", "C++", "SQL"]



# -----------------------------
# Language Detection (Update this too)
# -----------------------------
def detect_language(code):
    client = get_client()
    if not client:
        return "Unknown"

    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "Identify the programming language. Respond ONLY with Python, Java, C, C++, SQL or Unknown."
                },
                {
                    "role": "user",
                    "content": code
                }
            ],
            model="openai/gpt-oss-20b", # Swapped from prompt-guard to a fast generative model
            temperature=0,
            max_tokens=10
        )
        
        lang = response.choices[0].message.content.strip()
        
        if lang in SUPPORTED_LANGUAGES:
            return lang
        else:
            return "Unknown"

    except Exception:
        return "Unknown"


# -----------------------------
# Initialize LangChain LLM
# -----------------------------
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="openai/gpt-oss-120b", # Swapped to a generative model with an 8k context window
    temperature=0,
    max_tokens=20000 
)


# -----------------------------
# Main Review Function
# -----------------------------
def run_langchain_review(code):

    code = code[:2000]

    try:

        # Step 1 Language Detection
        language = detect_language(code)

        # Step 2 Bug Detection Tool
        bugs = static_review(code, language)

        # Step 3 Style Checker Tool
        style = check_python_style(code)

        # Step 4 LLM Final Analysis
        prompt = f"""
You are a senior software engineer performing a professional code review.

Generate a FULL analysis report.

Include ALL the following sections.

Programming Language
Confirm the detected language.

Code Understanding
Explain what the code does.

Bugs and Logical Errors
Use this bug analysis:
{bugs}

Code Style Review
Use this style analysis:
{style}

Security Issues
Identify possible vulnerabilities.

Performance Improvements
Suggest algorithm or efficiency improvements.

Optimized Code
Provide a clean optimized version of the code.

Future Scope
Suggest improvements and additional features.

Code to review:
{code}
"""

        response = llm.invoke(prompt)

        return response.content

    except Exception as e:
        return f"Error during analysis: {str(e)}"

# -----------------------------
# Initialize LangChain LLM
# -----------------------------

