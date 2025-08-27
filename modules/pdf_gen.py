# pdf_gen.py
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_pdf(lesson_text, quiz_text, topic, filename="output.pdf"):
    """Generate a PDF with lesson and quiz content"""
    try:
        c = canvas.Canvas(filename, pagesize=A4)
        width, height = A4

        # Title
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(width / 2, height - 50, f"AI Generated Study Material: {topic}")

        # Date
        c.setFont("Helvetica", 10)
        c.drawString(30, height - 70, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}")

        # Lesson
        c.setFont("Helvetica-Bold", 14)
        c.drawString(30, height - 100, "📘 Lesson:")
        text_obj = c.beginText(30, height - 120)
        text_obj.setFont("Helvetica", 11)
        for line in lesson_text.split('\n'):
            text_obj.textLine(line)
        c.drawText(text_obj)

        # Quiz
        y = text_obj.getY() - 20
        c.setFont("Helvetica-Bold", 14)
        c.drawString(30, y, "📝 Quiz:")
        text_obj2 = c.beginText(30, y - 20)
        text_obj2.setFont("Helvetica", 11)
        for line in quiz_text.split('\n'):
            text_obj2.textLine(line)
        c.drawText(text_obj2)

        c.showPage()
        c.save()
        print(f"✅ PDF saved as: {filename}")
        
    except Exception as e:
        print(f"❌ Error creating PDF: {e}")

# Test the function if run directly
if __name__ == "__main__":
    print("Testing PDF generator...")
    test_lesson = "This is a test lesson content."
    test_quiz = "This is a test quiz content."
    generate_pdf(test_lesson, test_quiz, "Test Topic", "test.pdf")
