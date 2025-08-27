# image_gen_alternative.py - Alternative image generation approaches
import os
import requests
from openai import OpenAI
import json

# Get API key from environment variable for security
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("Please set OPENAI_API_KEY environment variable")

client = OpenAI(api_key=api_key)

def generate_image_with_current_provider(topic):
    """Try with current provider"""
    
    try:
        response = client.images.generate(
            prompt=f"A clean educational diagram of {topic}",
            n=1,
            size="256x256"
        )
        return response.data[0].url
    except Exception as e:
        return f"Current provider error: {e}"

def get_free_image_url(topic):
    """Get a free educational image URL (placeholder)"""
    # This is a placeholder - you can replace with actual free image APIs
    free_images = {
        "photosynthesis": "https://example.com/photosynthesis.jpg",
        "math": "https://example.com/math.jpg",
        "science": "https://example.com/science.jpg"
    }
    
    return free_images.get(topic.lower(), "https://example.com/default.jpg")

def generate_image(topic):
    """Main function to generate image with fallback options"""
    print(f"🖼️ Trying to generate image for: {topic}")
    
    # Try current provider first
    result = generate_image_with_current_provider(topic)
    
    if "billing_hard_limit_reached" in result:
        print("❌ Billing limit reached. Here are your options:")
        print("1. Add credits to your account")
        print("2. Use a free image service")
        print("3. Use a different API provider")
        
        # Return a placeholder URL for now
        return get_free_image_url(topic)
    
    elif "error" in result.lower():
        print(f"❌ Error: {result}")
        return get_free_image_url(topic)
    
    else:
        print("✅ Image generated successfully!")
        return result

# Test the function
if __name__ == "__main__":
    topic = "Photosynthesis"
    image_url = generate_image(topic)
    print(f"\n🖼️ Final Image URL: {image_url}") 