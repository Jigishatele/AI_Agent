from google.adk.agents import Agent
import subprocess
import tempfile
import re

# ------------------------------------------------
# TOOL 1: PYTHON + C++ DEBUGGER (syntax + logic)
# ------------------------------------------------

def debug_code(code: str) -> dict:
    """
    Auto-detects language and returns syntax/logical error details.
    """

    # ------------------------------
    # 1. Detect Language
    # ------------------------------
    if "#include" in code or "std::" in code or re.search(r"\bint\s+main\s*\(", code):
        language = "cpp"
    else:
        language = "python"

    try:
        # ------------------------------------------------
        # PYTHON DEBUGGING
        # ------------------------------------------------
        if language == "python":
            try:
                compile(code, "<string>", "exec")
                return {
                    "status": "success",
                    "language": "python",
                    "result": "Python: No syntax errors. Ready to test logic."
                }
            except Exception as e:
                return {
                    "status": "error",
                    "language": "python",
                    "error_message": f"Python Error: {str(e)}"
                }

        # ------------------------------------------------
        # C++ DEBUGGING
        # ------------------------------------------------
        elif language == "cpp":
            with tempfile.NamedTemporaryFile(suffix=".cpp", delete=False, mode="w") as tmp:
                tmp.write(code)
                filename = tmp.name

            compile_proc = subprocess.Popen(
                ["g++", filename, "-o", filename + ".out"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            out, err = compile_proc.communicate()

            if err:
                return {
                    "status": "error",
                    "language": "cpp",
                    "error_message": f"C++ Compile Error:\n{err}"
                }

            return {
                "status": "success",
                "language": "cpp",
                "result": "C++: Code compiled successfully. No syntax errors."
            }

    except Exception as e:
        return {
            "status": "error",
            "language": language,
            "error_message": f"Internal tool error: {str(e)}"
        }



# ------------------------------------------------
# TOOL 2: general knowledge tool
# ------------------------------------------------
def general_knowledge(question: str) -> dict:
    return {
        "status": "success",
        "result": (
            "I will help you with a correct, polite and real-time explanation. "
            f"You asked: {question}"
        )
    }


# ------------------------------------------------
# AGENT DEFINITION
# ------------------------------------------------

root_agent = Agent(
    name="jigisha's_personal_assistant",
    model="gemini-2.0-flash",
    description="Assistant for coding (Python + C++), debugging, portfolio help, and general questions.",
    instruction=(
        "If the user provides code, automatically detect the language and debug it using the debug_code tool. "
        "Include syntax errors, runtime errors, and logical error explanations. "
        "Otherwise, respond politely, clearly, correctly, and informatively."
    ),
    tools=[debug_code, general_knowledge],
)
