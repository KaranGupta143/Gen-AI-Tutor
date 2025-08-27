# run_quiz_gen.py
try:
    from quiz_gen import generate_quiz

    topic = "Photosynthesis"
    print("Generating quiz for:", topic)
    
    quiz = generate_quiz(topic)

    print("\n📝 Generated Quiz:\n")
    print(quiz)
    
except Exception as e:
    print(f"Error: {e}")
