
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
    Create a beginner-friendly quiz about '{topic}'.
    Generate {num_questions} multiple-choice questions.

    PART 1: QUESTIONS
    1. Display all {num_questions} questions first.
    2. Give four options (A, B, C, D) for each question.
    3. Do NOT reveal the correct answers here.
    4. Do NOT include explanations here.

    PART 2: ANSWER KEY
    1. Display the correct answer for each question.
    2. Give a short explanation for each answer.

    Important:
    - Display all questions before the answer key.
    - Keep the answer key separate at the end.
    - Use simple, beginner-friendly language.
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
