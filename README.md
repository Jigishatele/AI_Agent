📌 Jigisha's Personal Assistant – ADK Multi-Tool Agent

A multi-purpose AI assistant built using Google ADK (Agent Development Kit) and Gemini 2.0 Flash.
This agent helps with:

✔ Python bug fixing (syntax + logical hints)

✔ C++/python bug explanations

✔ Portfolio/Resume guidance

✔ General knowledge Q&A

✔ Real-time polite, human-like responses

This project is lightweight, easy to run, and beginner-friendly.

🚀 Features
🛠 Coding Tools

Python/ C++ Syntax Checker Tool
Detects syntax errors in Python/C++ code and returns clean error messages.

Logical Bug Assistance (LLM-Based)
The agent can analyze the logic and explain mistakes in both Python & C++ code.

💬 General Knowledge

A simple tool that handles general questions with polite and updated answers.

🤖 Smart Agent Reasoning

Uses Gemini 2.0 Flash for:

final responses
fixing logical bugs
suggesting improvements
generating explanations



🧰 Installation
1️⃣ Clone the Repository
git clone https://github.com/yourusername/multi_tool_agent.git
cd multi_tool_agent

2️⃣ Create a Virtual Environment
python -m venv .venv

3️⃣ Activate It

Windows:

.\.venv\Scripts\activate

4️⃣ Install Dependencies
pip install -r requirements.txt

Add your API Key:
GOOGLE_API_KEY = "your_key_here"

▶️ Running the Agent
Run through terminal:
adk run my_agent or python main.py


You will see:

Running agent jigisha_personal_assistant, type exit to exit.
[user]:


Start chatting!

for web use this command:
adk web --port 8000