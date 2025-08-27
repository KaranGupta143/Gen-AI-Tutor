# image_gen.py
import os
from openai import OpenAI

# Get API key from environment variable for security
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("Please set OPENAI_API_KEY environment variable")

client = OpenAI(api_key=api_key)

def generate_image(topic):
    prompt = f"A clean, minimal educational diagram of {topic}, for high school students, white background, no text."

    try:
        # Try with smaller size first to reduce cost
        response = client.images.generate(
            prompt=prompt,
            n=1,
            size="256x256"  # Smaller size to reduce cost
        )

        image_url = response.data[0].url
        return image_url
        
    except Exception as e:
        error_msg = str(e)
        if "billing_hard_limit_reached" in error_msg:
            return "❌ Billing limit reached. Please add credits to your account to generate images."
        elif "invalid_api_key" in error_msg:
            return "❌ Invalid API key. Please check your API key."
        else:
            return f"❌ Error generating image: {error_msg}"
