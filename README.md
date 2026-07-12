# ✨ Lumi – AI Learning Companion

Lumi is an AI-powered educational assistant built with Python, Streamlit, and Google Gemini. It helps students learn concepts through interactive explanations, real-life examples, quizzes, and intelligent conversations in a modern, responsive interface.
---
## 🚀 Features

- 📘 Learn Mode
  - Step-by-step explanations
  - Adaptive difficulty levels
  - Key takeaways
  - Follow-up questions

- 🌍 Real-Life Examples
  - Practical analogies
  - Everyday examples

- 🧠 Challenge Me
  - AI-generated quizzes
  - Instant scoring
  - Performance summary

- 💬 Ask Lumi
  - AI-powered educational assistant
  - Context-aware responses

- 📄 Download Notes
  - Export lessons as PDF

- 🎨 Modern UI
  - Responsive design
  - Dark theme
  - Mobile-friendly
  - Session statistics

---

## 🛠 Tech Stack

- Python
- Streamlit
- Google Gemini API
- Pydantic
- ReportLab
- python-dotenv

---

## 📂 Project Structure

```text
lumi-ai/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── config/
├── core/
├── models/
├── services/
└── ui/

⚙️ Installation
Clone the repository
git clone https://github.com/smiley-13/Lumi_ai.git
cd Lumi_ai
Create a virtual environment
python -m venv .venv
Activate it

Windows

.venv\Scripts\activate

Linux/macOS

source .venv/bin/activate
Install dependencies
pip install -r requirements.txt
Create a .env file from .env.example and add your Gemini API key.
Run the application
streamlit run app.py
