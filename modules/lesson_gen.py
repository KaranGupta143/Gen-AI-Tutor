import os
from openai import OpenAI

# Get API key from environment variable for security
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("Please set OPENAI_API_KEY environment variable")

client = OpenAI(api_key=api_key)

def generate_lesson(topic):
    prompt = f"""
    Create a clear and engaging high school level lesson on "{topic}".
    Include:
    - An introduction
    - 3-4 key points (use bullet points)
    - A real-world example
    - A short conclusion
    Make it understandable and structured.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating lesson: {e}"
