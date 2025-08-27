# chat_tutor.py
import os
from openai import OpenAI

# Get API key from environment variable for security
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("Please set OPENAI_API_KEY environment variable")

client = OpenAI(api_key=api_key)

def ask_tutor(question, topic):
    prompt = f"You are a helpful AI tutor. Answer the following question about '{topic}' in a clear, simple, and educational way.\n\nQuestion: {question}"

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content
    except Exception as e:
        return f"Error getting tutor response: {e}"
