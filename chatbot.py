
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("Error: API key not found. Check your .env file.")
    raise SystemExit(1)

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTION = """
You are a helpful study assistant for a college student.
Explain concepts in simple language.
Give examples wherever possible.
"""


def ask_llm(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=SYSTEM_INSTRUCTION + "\n" + prompt
        )

        return response.text

    except Exception as e:
        print("Sorry! Something went wrong.")
        print("Actual error:", e)
        return None



# Terminal chatbot
print("Welcome to AI Study Assistant!")
print("Type 'quit' to exit.")

while True:
    question = input("\nAsk your study question: ")

    if question.strip().lower() == "quit":
        print("Goodbye! Happy Learning.")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    answer = ask_llm(question)

    if answer:
        print("\nAI Assistant:", answer)
