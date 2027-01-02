
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from conversation import Conversation
from prompts import SYSTEM_PROMPT
from templates import explain_concept, quiz_me, summarize_topic


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("Error: API key not found. Check your .env file.")
    raise SystemExit(1)


# Connect to Gemini
client = genai.Client(api_key=API_KEY)


# Send conversation history to Gemini
def ask_llm(messages):
    try:
        # Get system prompt separately
        system_prompt = messages[0]["content"]

        # Convert conversation into Gemini message format
        chat_history = []

        for message in messages[1:]:
            role = message["role"]

            if role == "assistant":
                role = "model"

            chat_history.append({
                "role": role,
                "parts": [{"text": message["content"]}]
            })

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=chat_history,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt
            )
        )

        return response.text

    except Exception as e:
        print("Sorry! Something went wrong.")
        print("Actual error:", e)
        return None


# Create conversation memory
conversation = Conversation()


# Terminal chatbot
print("=" * 45)
print("       Welcome to StudyBuddy!")
print("=" * 45)

print("\nCommands:")
print("/explain <topic> - Explain a concept")
print("/quiz <topic>    - Generate a quiz")
print("/summary <topic> - Summarize a topic")
print("quit             - Exit StudyBuddy")


while True:

    question = input("\nYou: ").strip()

    if question.lower() == "quit":
        print("\nStudyBuddy: Goodbye! Happy Learning.")
        break

    if not question:
        print("Please enter a question.")
        continue

    # Check prompt templates
    if question.startswith("/explain "):
        topic = question[len("/explain "):].strip()

        if not topic:
            print("Please enter a topic.")
            continue

        prompt = explain_concept(topic)

    elif question.startswith("/quiz "):
        topic = question[len("/quiz "):].strip()

        if not topic:
            print("Please enter a topic.")
            continue

        prompt = quiz_me(topic)

    elif question.startswith("/summary "):
        topic = question[len("/summary "):].strip()

        if not topic:
            print("Please enter a topic.")
            continue

        prompt = summarize_topic(topic)

    else:
        # Normal conversation
        prompt = question

    # Store user's message
    conversation.add_message("user", prompt)

    # Send complete conversation history
    answer = ask_llm(conversation.get_messages())

    if answer:
        print("\nStudyBuddy:", answer)

        # Store assistant's response
        conversation.add_message("assistant", answer)
