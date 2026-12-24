# 🤖 AI Study Assistant – First LLM API Call

<p align="center">
  <b>My First Generative AI Project | SkillMe – Week 1</b>
</p>

## 📌 About the Project

AI Study Assistant is a beginner-friendly, terminal-based chatbot developed using Python and Google's Gemini API.

It allows users to ask study-related questions and receive AI-generated explanations in real time.

This project helped me understand how Large Language Models (LLMs) work through API integration and how to build a simple AI-powered application.

## ✨ Features

- 💬 Interactive terminal-based chatbot.
- 🤖 AI-generated responses using Google Gemini.
- 📚 Helps users understand technical and study-related topics.
- 🔐 Secure API key management using `.env`.
- ⚠️ Basic error handling for API failures.
- 🚪 Simple exit functionality using `quit`.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **AI Model:** Google Gemini (`gemini-3.5-flash-lite`)
- **API Integration:** Google GenAI SDK
- **Environment Management:** python-dotenv
- **Version Control:** Git and GitHub

## 📂 Project Structure

```text
First_LLM_API_Call/
│
├── chatbot.py
├── README.md
├── .gitignore
└── .env  (stored locally, not uploaded)
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vashistasri57/First_LLM_API_Call.git
```

### 2. Navigate to the project folder

```bash
cd First_LLM_API_Call
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate
```

### 4. Install required libraries

```bash
pip install google-genai python-dotenv
```

### 5. Configure your API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own Gemini API key.

### 6. Run the application

```bash
python chatbot.py
```

## 💻 Sample Interaction

```text
Welcome to AI Study Assistant!

Ask your study question: What is Python?

AI Study Assistant:
Python is a high-level, interpreted programming language...

Ask your study question: quit

Goodbye! Happy Learning.
```

*Sample response shortened for illustration.*

## 🔒 Security

- API keys are stored in a local `.env` file.
- `.env` is excluded through `.gitignore`.
- Never upload API keys or other sensitive credentials to GitHub.

## 🎓 What I Learned

Through this project, I gained practical experience in:

- Making my first LLM API call.
- Connecting Python applications with Google Gemini.
- Understanding basic LLM integration.
- Managing API keys using environment variables.
- Handling API errors.
- Using Git and GitHub for version control.

## 🚀 Future Improvements

- Add conversation history.
- Improve response formatting.
- Add subject-based learning modes.
- Build a graphical user interface.

## 👩‍💻 Author

**Yellala Vashista Sri**

B.Tech – Computer Science and Engineering (Data Science)

- GitHub: [@vashistasri57](https://github.com/vashistasri57)
- LinkedIn: [Yellala Vashista Sri](https://www.linkedin.com/in/yellalavashistasri57/)

---

⭐ **Built with Python, curiosity, and a passion for Generative AI.**

