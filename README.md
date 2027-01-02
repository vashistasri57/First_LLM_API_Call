# 🤖 StudyBuddy: AI-Powered Study Assistant

**A Context-Aware Generative AI Study Assistant | SkillMe – Week 1 & Week 2**

StudyBuddy is a Python-based, terminal-powered AI study assistant designed to help college students understand technical concepts, practise through quizzes, and revise important topics. Built using the Google Gemini API, it combines prompt engineering, reusable prompt templates, and conversation memory to deliver more structured and context-aware learning experiences.

## ✨ Features

- 🧠 **Conversation Memory:** Maintains conversation context by retaining the system prompt and the latest 10 conversation messages, allowing meaningful follow-up questions.
- 📝 **Prompt Engineering:** Uses a carefully designed system prompt to define the assistant's role, behaviour, communication style, and responsibilities.
- 📚 **Reusable Prompt Templates:** Provides structured templates for concept explanations, quizzes, and topic summaries.
- 🧩 **Modular Architecture:** Separates prompt instructions, templates, conversation history, and API integration into individual Python files.
- 💬 **Context-Aware Responses:** Understands follow-up questions based on previous conversation history.
- 🔐 **Secure API Configuration:** Stores the Gemini API key in a local `.env` file excluded from Git.
- ⚠️ **Error Handling:** Includes basic handling for missing API keys and API request errors.

## ⚡ Available Commands

| Command | Description |
|---|---|
| `/explain <topic>` | Explains a concept with a definition, key points, practical example, and summary. |
| `/quiz <topic>` | Generates beginner-friendly multiple-choice questions with answers and explanations. |
| `/summary <topic>` | Creates a concise summary for quick revision. |
| Any other question | Starts a normal context-aware conversation. |
| `quit` | Exits the application. |

## 🛠️ Technologies Used

- **Python** – Application development
- **Google Gemini API** – AI-powered response generation
- **Google GenAI SDK** – Gemini API integration
- **python-dotenv** – Environment variable management
- **Git & GitHub** – Version control and project hosting

## ⚙️ How It Works

StudyBuddy processes user input, applies the appropriate prompt template when a command is entered, combines it with conversation history, and sends the request to Gemini.

```mermaid
flowchart TD
    A[User Input] --> B{Command?}
    B -->|/explain| C[Explain Template]
    B -->|/quiz| D[Quiz Template]
    B -->|/summary| E[Summary Template]
    B -->|Normal Question| F[Direct Question]
    C --> G[Conversation History]
    D --> G
    E --> G
    F --> G
    G --> H[System Prompt + Gemini API]
    H --> I[Generate Response]
    I --> J[Display Response]
    J --> K[Save Response to History]
    K --> A
```

### Core Components

- `prompts.py` – Defines the system prompt and StudyBuddy's behaviour.
- `templates.py` – Contains reusable templates for explanations, quizzes, and summaries.
- `conversation.py` – Manages conversation history and retains the latest 10 messages alongside the system prompt.
- `chatbot.py` – Handles user interaction, Gemini API integration, command processing, and response generation.

## 💻 Example Session

```text
=============================================
           Welcome to StudyBuddy!
=============================================

Commands:
/explain <topic> - Explain a concept
/quiz <topic>    - Generate a quiz
/summary <topic> - Summarize a topic
quit             - Exit StudyBuddy

You: /explain Python functions

StudyBuddy:
A Python function is a reusable block of code
designed to perform a specific task.

You: What is a parameter?

StudyBuddy:
A parameter is a variable listed in a function
definition. It receives a value when the function
is called.

You: /quiz Python loops

StudyBuddy:
Here is a beginner-friendly quiz about Python loops...
```

*Example format of an interaction; actual Gemini responses may vary.*

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key from [Google AI Studio](https://aistudio.google.com/)

### 1. Clone the Repository

```bash
git clone https://github.com/vashistasri57/First_LLM_API_Call.git
cd First_LLM_API_Call
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install google-genai python-dotenv
```

### 5. Configure the API Key

Create a `.env` file in the project root directory and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual Gemini API key.

### 6. Run StudyBuddy

```bash
python chatbot.py
```

Start asking questions or use the available commands to explore StudyBuddy!

## 📂 Project Structure

```text
First_LLM_API_Call/
│
├── chatbot.py        # Main application and Gemini API integration
├── prompts.py        # System prompt and assistant instructions
├── templates.py      # Reusable prompt templates
├── conversation.py   # Conversation history and memory management
├── .env              # API key (local only, not uploaded)
├── .gitignore        # Excludes sensitive and unnecessary files
└── README.md         # Project documentation
```

## 🔒 Security

- API keys are stored in a local `.env` file.
- `.env` is included in `.gitignore` to prevent accidental uploads.
- Never share or commit your actual API key to GitHub.
- Use your own Gemini API key to run the application.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Making my first LLM API integration using Python and Gemini.
- Designing effective system prompts using prompt engineering.
- Building reusable prompt templates for different learning tasks.
- Managing conversation history to support contextual follow-up questions.
- Organising Python applications using a modular file structure.
- Working with environment variables to protect API credentials.
- Handling API requests and basic errors.

## 📸 Project Demo

The application runs in the terminal and supports concept explanations, quizzes, summaries, and context-aware follow-up conversations.

**Screenshot:** Add a screenshot of your StudyBuddy application running in the VS Code terminal here.

<!-- Replace this comment with your screenshot after uploading it to the repository. -->

## 🔮 Future Improvements

- [ ] Interactive quiz scoring and performance evaluation.
- [ ] Save and load previous conversations.
- [ ] Add adjustable difficulty levels.
- [ ] Build a graphical user interface.
- [ ] Track learning progress and provide personalised recommendations.

## 👩‍💻 Author

**Yellala Vashista Sri**  
B.Tech – Computer Science and Engineering (Data Science)

[GitHub](https://github.com/vashistasri57) · 
[LinkedIn](https://www.linkedin.com/in/yellalavashista57/)

*Developed as part of the SkillMe Generative AI Learning Journey.*

---

⭐ If you find this project useful, consider starring the repository!
