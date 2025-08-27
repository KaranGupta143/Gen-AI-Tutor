# test_image_gen.py - Test file to show image generation structure
import os
from openai import OpenAI

# Get API key from environment variable for security
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("Please set OPENAI_API_KEY environment variable")

client = OpenAI(api_key=api_key)

def test_image_generation():
    print("🖼️ Testing Image Generation Setup...")
    
    # Test 1: Check if we can connect to the API
    try:
        # Try a simple text generation first to test the connection
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "Say 'API connection successful'"}],
            max_tokens=10
        )
        print("✅ API Connection: SUCCESS")
        print(f"Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"❌ API Connection: FAILED - {e}")
        return
    
    # Test 2: Try image generation
    print("\n🖼️ Testing Image Generation...")
    try:
        response = client.images.generate(
            prompt="A simple green leaf for photosynthesis",
            n=1,
            size="256x256"
        )
        
        image_url = response.data[0].url
        print("✅ Image Generation: SUCCESS")
        print(f"🖼️ Image URL: {image_url}")
        
    except Exception as e:
        error_msg = str(e)
        if "billing_hard_limit_reached" in error_msg:
            print("❌ Image Generation: BILLING LIMIT REACHED")
            print("\n💡 Solutions:")
            print("1. Add credits to your account")
            print("2. Use a different API provider")
            print("3. Try a smaller image size")
        else:
            print(f"❌ Image Generation: FAILED - {error_msg}")

if __name__ == "__main__":
    test_image_generation() 