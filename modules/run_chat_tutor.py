# run_chat_tutor.py
try:
    from chat_tutor import ask_tutor

    topic = "Photosynthesis"
    print(f"🤖 AI Tutor for: {topic}")
    print("💬 Ask any question about the topic...")
    
    question = input("💬 Your question: ")

    answer = ask_tutor(question, topic)

    print("\n🤖 Tutor's Answer:\n")
    print(answer)
    
except Exception as e:
    print(f"❌ Error: {e}")
