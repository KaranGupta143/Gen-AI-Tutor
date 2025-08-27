import os
from openai import OpenAI

try:
    # Get API key from environment variable for security
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        raise ValueError("Please set OPENAI_API_KEY environment variable")
    
    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
      model="gpt-4o-mini",
      messages=[
        {"role": "user", "content": "write a haiku about ai"}
      ]
    )

    print(response.choices[0].message.content)

except Exception as e:
    print(f"Error: {e}")
