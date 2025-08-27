# app.py
import gradio as gr
import sys

print("🚀 Starting AI Learning Companion...")

try:
    from modules.lesson_gen import generate_lesson
    from modules.quiz_gen import generate_quiz
    from modules.pdf_gen import generate_pdf
    from modules.chat_tutor import ask_tutor
    print("✅ All modules imported successfully!")
except ImportError as e:
    print(f"❌ Error importing modules: {e}")
    print("Error: Some modules are missing. Please check your file structure.")
    sys.exit(1)

def generate_all(topic):
    print(f"📚 Generating content for topic: {topic}")
    try:
        lesson = generate_lesson(topic)
        quiz = generate_quiz(topic)
        pdf_filename = f"{topic.lower().replace(' ', '_')}.pdf"
        generate_pdf(lesson, quiz, topic, filename=pdf_filename)
        print(f"✅ Generated: {pdf_filename}")
        return lesson, quiz, pdf_filename
    except Exception as e:
        print(f"❌ Error in generate_all: {e}")
        return f"Error: {e}", f"Error: {e}", None

def tutor_chat_interface(message, history, topic):
    print(f"💬 Chat question: {message}")
    try:
        reply = ask_tutor(message, topic)
        history.append((message, reply))
        return history, history
    except Exception as e:
        print(f"❌ Error in chat: {e}")
        error_reply = f"Error: {e}"
        history.append((message, error_reply))
        return history, history

print("🔧 Setting up Gradio interface...")

with gr.Blocks(title="📚 AI Learning Companion") as demo:
    gr.Markdown("# 📘 AI StudyMate\nGenerate lessons, quizzes, and chat with an AI tutor!")

    topic = gr.Textbox(label="Enter a topic (e.g., Photosynthesis)", placeholder="e.g., Photosynthesis")

    with gr.Row():
        lesson_out = gr.Textbox(label="Generated Lesson", lines=15)
        quiz_out = gr.Textbox(label="Generated Quiz", lines=10)

    generate_btn = gr.Button("🚀 Generate Lesson + Quiz + PDF")

    pdf_out = gr.File(label="📄 Download PDF")

    generate_btn.click(fn=generate_all, inputs=topic, outputs=[lesson_out, quiz_out, pdf_out])

    gr.Markdown("## 🧑‍🏫 Ask AI Tutor")

    chatbot = gr.Chatbot(label="AI Tutor")
    msg = gr.Textbox(placeholder="Ask a follow-up question...")

    msg.submit(fn=tutor_chat_interface, inputs=[msg, chatbot, topic], outputs=[chatbot, chatbot])

print("🌐 Launching web interface...")
demo.launch()
