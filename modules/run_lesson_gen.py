# run_lesson_gen.py
try:
    from lesson_gen import generate_lesson
    
    topic = "Photosynthesis"  # ← Yahan topic change kar sakta hai
    print("Generating lesson for:", topic)
    
    lesson = generate_lesson(topic)
    print("\n🧠 Generated Lesson:\n")
    print(lesson)
    
except Exception as e:
    print(f"Error: {e}")
