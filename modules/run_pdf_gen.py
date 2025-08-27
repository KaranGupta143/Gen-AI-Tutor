# run_pdf_gen.py
try:
    from lesson_gen import generate_lesson
    from quiz_gen import generate_quiz
    from pdf_gen import generate_pdf

    topic = "Photosynthesis"
    print(f"📚 Generating study material for: {topic}")

    print("📘 Generating lesson...")
    lesson = generate_lesson(topic)
    
    print("📝 Generating quiz...")
    quiz = generate_quiz(topic)

    print("📄 Creating PDF...")
    generate_pdf(lesson, quiz, topic, filename="photosynthesis.pdf")
    
    print("✅ All done! Check 'photosynthesis.pdf' in your current directory.")
    
except Exception as e:
    print(f"❌ Error: {e}")
