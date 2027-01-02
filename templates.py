
# Prompt Templates for StudyBuddy


def explain_concept(topic):
    prompt = f"""
    Explain the topic '{topic}' to a college student.

    Follow this format:

    1. Definition
    2. Simple explanation
    3. Important points
    4. Practical example
    5. Short summary

    Use simple language.
    """
    return prompt


def quiz_me(topic, num_questions=5):
    prompt = f"""
    Create a quiz about '{topic}'.

    Generate {num_questions} questions.

    Include:
    1. Multiple-choice questions.
    2. Four options for each question.
    3. Correct answers.
    4. A short explanation for each answer.

    Keep the difficulty beginner-friendly.
    """
    return prompt


def summarize_topic(topic):
    prompt = f"""
    Summarize '{topic}' in simple language.

    Include:
    1. Main concepts.
    2. Important points.
    3. One practical example.
    """
    return prompt
