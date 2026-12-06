# Code-Reviewer-Agent
# Code-Reviewer-Agent
An AI-powered code review assistant that combines static code analysis, style checking, and Large Language Model (LLM) orchestration to provide clear, actionable feedback on your code.

#Overview

Code Reviewer Agent streamlines the code review process by running specialized review modules—such as static bug analysis and style checking—and synthesizing their findings through an LLM orchestrator. It helps developers catch issues early, enforce clean coding standards, and improve overall maintainability.

#Key Features

Static Code Analysis: Identifies potential bugs, syntax issues, and structural problems via reviewers/static_reviewer.py.

Automated Style Checking: Evaluates code formatting and adherence to best practices via agents/style_agent.py.

LLM Orchestration: Uses LangChain (llm/langchain_integration.py and llm/orchestrator.py) to coordinate review agents and generate human-readable, constructive feedback.

Modular Architecture: Easily extensible design for adding new language reviewers, linters, or custom AI agents.

#Project Structure

code_reviewer_agent/
├── agents/
│   └── style_agent.py            # Style and best-practices checking agent
├── llm/
│   ├── langchain_integration.py  # LangChain and LLM client configuration
│   └── orchestrator.py           # Orchestrates agents and compiles final reviews
├── reviewers/
│   └── static_reviewer.py        # Static analysis and bug detection module
├── app.py                        # Main application entry point
├── requirements.txt              # Python package dependencies
├── .gitignore                    # Git ignore rules
└── README.md                     # Project documentation


#Prerequisites

Python 3.9 or higher

pip (Python package manager)

An API key for your configured LLM provider (e.g., Groq, OpenAI, or Gemini)

#Installation & Setup

1. Clone the Repository

git clone https://github.com/Naveen200326/Code-Reviewer-Agent.git
cd Code-Reviewer-Agent


2. Create and Activate a Virtual Environment

Windows (Command Prompt / PowerShell):

python -m venv .venv
.venv\Scripts\activate


macOS / Linux:

python3 -m venv .venv
source .venv/bin/activate


3. Install Dependencies

pip install -r requirements.txt


4. Configure Environment Variables

Create a .env file in the root directory of the project and add your LLM API key:

# Example (replace with the variable name used in your project)
GROQ_API_KEY=your_api_key_here


Note: Never commit your .env file to version control. It is already listed in .gitignore.

#Usage

Run the application from the root directory:

python app.py
