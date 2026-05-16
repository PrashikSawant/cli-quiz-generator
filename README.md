# 📝 CLI Quiz Generator

> Day 7 of my AI Engineering Journey — Generate quizzes 
> on any topic instantly with AI.

---

## 💭 The Problem I Solved

Studying is passive. Reading notes doesn't test if you actually learned.

This app makes studying active.

Type any topic → AI generates a full quiz with multiple choice 
questions, shuffled options, instant feedback, and scoring.

Perfect for testing yourself on anything you are learning.

---

## ✨ Features

- 🎯 **Generate quizzes** — any topic, any difficulty level
- 📊 **3 difficulty levels** — easy, medium, hard
- 🔀 **Randomized** — questions and options shuffled every time
- ✅ **Instant feedback** — know if you are right or wrong immediately
- 💯 **Scoring system** — percentage and grade at the end
- 💾 **Save quizzes** — take the same quiz multiple times
- 📚 **Quiz history** — track all your past quizzes and scores

---

## 🎓 Difficulty Levels

| Level | Focus |
|-------|-------|
| Easy | Basic definitions and facts |
| Medium | Application of concepts |
| Hard | Analysis and complex scenarios |

---

## 🔑 How It Works

```
You provide:
- Topic
- Difficulty level
- Number of questions
         ↓
AI generates formatted quiz
         ↓
Questions shuffled randomly
         ↓
You take quiz interactively
         ↓
Instant feedback + final score
         ↓
Quiz saved to history with score
```

---

## ⚙️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core programming language |
| Groq API | AI inference platform |
| LLaMA 3.3 70B | The underlying language model |
| JSON | Quiz storage |
| random | Shuffling questions and options |
| python-dotenv | Secure API key management |
| Git & GitHub | Version control |

---

## 🚀 How to Run

1. Clone the repository
```bash
   git clone https://github.com/PrashikSawant/cli-quiz-generator.git
   cd cli-quiz-generator
```

2. Install dependencies
```bash
   pip install groq python-dotenv
```

3. Create a `.env` file
```
   GROQ_API_KEY=your-key-here
```

4. Run the app
```bash
   python main.py
```

---

## 📚 What I Learned

- How to generate structured output from AI with specific formatting
- How the random module works — shuffling lists, picking random items
- How to parse AI-generated text into structured data (questions, options, answers)
- How to build an interactive quiz interface in terminal
- How to track scores and update saved data in JSON

---

## 🗺️ What's Next

- 🔜 Multi-turn Debate Bot
- 🔜 PDF Reader + Q&A
- 🔜 Full RAG System with ChromaDB

---

## 👨‍💻 About Me

I am Prashik — an aspiring AI Engineer on a 4-month intensive
journey to become job-ready in Generative AI Engineering.

Follow my journey → [LinkedIn](https://www.linkedin.com/in/prashik-sawant-ds)
See all projects → [GitHub](https://github.com/PrashikSawant)

---

*Day 7 of 120 | May 16, 2026 | Status: ✅ Complete*
