import subprocess
import tempfile
import os


def check_python_style(code):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
        tmp.write(code.encode())
        tmp_path = tmp.name

    try:
        result = subprocess.run(
            ["flake8", tmp_path],
            capture_output=True,
            text=True
        )

        return result.stdout if result.stdout else "✅ No style issues found!"

    finally:
        os.remove(tmp_path)


def format_python_code(code):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
        tmp.write(code.encode())
        tmp_path = tmp.name

    try:
        subprocess.run(["black", tmp_path], capture_output=True)

        with open(tmp_path, "r") as f:
            formatted = f.read()

        return formatted

    finally:
        os.remove(tmp_path)
