# quiz_gen.py
import os
from openai import OpenAI

# Get API key from environment variable for security
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("Please set OPENAI_API_KEY environment variable")

client = OpenAI(api_key=api_key)

def generate_quiz(topic):
    prompt = f"""
    Create 5 multiple choice questions (MCQs) on the topic "{topic}".
    Each question must have:
    - A clear question
    - 4 options labeled a), b), c), d)
    - One correct answer at the end
    Format:
    Q1: ...
    a) ...
    b) ...
    c) ...
    d) ...
    Answer: ...
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating quiz: {e}"
