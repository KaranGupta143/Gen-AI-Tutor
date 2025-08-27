# run_image_gen.py
try:
    from image_gen import generate_image

    topic = "Photosynthesis"

    print(f"\n🖼️ Generating image for: {topic}...")
    image_url = generate_image(topic)

    print("\n🖼️ Image URL:\n", image_url)
    
except Exception as e:
    print(f"Error: {e}")
