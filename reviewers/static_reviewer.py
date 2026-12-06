def static_review(code: str, language: str) -> str:
    feedback = f"### 🔍 {language} Code Review (Static Mode)\n\n"

    if not code.strip():
        return "❌ Error: No code provided for analysis."

    # Heuristic Checks
    if len(code) < 40:
        feedback += "- ⚠️ **Length**: The code snippet is very short; consider adding more context for a better review.\n"

    if language == "Python":
        if "def " not in code and "class " not in code:
            feedback += "- 💡 **Tip**: No functions or classes detected. Organized code is easier to maintain.\n"
        if "try:" not in code:
            feedback += "- 🛡️ **Safety**: Consider adding `try-except` blocks to handle potential runtime errors.\n"

    elif language == "Java":
        if "public class" not in code:
            feedback += "- ☕ **Structure**: Java code typically requires a public class wrapper.\n"

    elif language in ["C", "C++"]:
        if ("malloc" in code or "new " in code) and ("free" not in code and "delete" not in code):
            feedback += "- 🧠 **Memory**: Detected memory allocation without visible deallocation. Watch for leaks!\n"

    elif language == "SQL":
        if "WHERE" not in code.upper() and "DELETE" in code.upper():
            feedback += "- 🚨 **Danger**: Found a DELETE statement without a WHERE clause. This is high-risk!\n"

    feedback += "\n\n*Note: This review was generated using static rules because the AI agent is currently in fallback mode.*"
    return feedback