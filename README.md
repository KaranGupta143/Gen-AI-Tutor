# 📚 AI Tutor - GPT-4 Powered Smart Learning Assistant

An AI-powered educational assistant that generates **lessons**, **quizzes**, **study materials (PDFs)**, **illustrative images**, and provides **interactive Q&A support** — all dynamically based on any topic input by the user.

> 🚀 Built for hackathons, students, educators, and lifelong learners!

---

## ✨ Features

- ✅ Auto-generated lesson summaries
- ✅ GPT-based MCQ quiz generation
- ✅ Study material exported to clean PDFs
- ✅ Image generation using AI (e.g., DALL·E)
- ✅ Interactive Q&A tutor (ChatGPT-style)
- ✅ Modular Python code (easy to extend)
- ✅ Gradio-based UI (optional)

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd ai-tutor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**
   ```bash
   # On Windows
   set OPENAI_API_KEY=your_api_key_here
   
   # On macOS/Linux
   export OPENAI_API_KEY=your_api_key_here
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   - Go to `http://localhost:7860`
   - Start generating lessons and quizzes!

---

## 📁 Project Structure

```
ai-tutor/
├── app.py                 # Main Gradio application
├── requirements.txt       # Python dependencies
├── modules/              # Core functionality modules
│   ├── lesson_gen.py     # Lesson generation
│   ├── quiz_gen.py       # Quiz generation
│   ├── pdf_gen.py        # PDF creation
│   ├── chat_tutor.py     # AI tutor chat
│   └── image_gen.py      # Image generation
├── assets/               # Configuration and assets
└── README.md            # This file
```

---

## 🔧 Configuration

### Environment Variables
- `OPENAI_API_KEY`: Your OpenAI API key (required)

### Getting an OpenAI API Key
1. Visit [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create an account or sign in
3. Generate a new API key
4. Set it as an environment variable

---

## 🛠️ Development

### Running Individual Modules
```bash
# Test lesson generation
python modules/run_lesson_gen.py

# Test quiz generation
python modules/run_quiz_gen.py

# Test PDF generation
python modules/run_pdf_gen.py

# Test chat tutor
python modules/run_chat_tutor.py
```

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
