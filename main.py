from groq import Groq
from dotenv import load_dotenv
import os
import json
import time
import random
from datetime import datetime

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ── COLORS ────────────────────────────────────────────────────────────────────
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
RED    = "\033[91m"
BOLD   = "\033[1m"
RESET  = "\033[0m"
DIM    = "\033[2m"
PURPLE = "\033[95m"

QUIZ_FILE = "quizzes.json"

# ── FILE FUNCTIONS ────────────────────────────────────────────────────────────
def load_quizzes():
    if not os.path.exists(QUIZ_FILE):
        return []
    with open(QUIZ_FILE, "r") as f:
        return json.load(f)

def save_quiz(topic, difficulty, questions):
    quizzes = load_quizzes()
    quiz = {
        "id": len(quizzes) + 1,
        "topic": topic,
        "difficulty": difficulty,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "questions": questions,
        "score": None
    }
    quizzes.append(quiz)
    with open(QUIZ_FILE, "w") as f:
        json.dump(quizzes, f, indent=4)
    return quiz

def update_quiz_score(quiz_id, score, total):
    quizzes = load_quizzes()
    for q in quizzes:
        if q["id"] == quiz_id:
            q["score"] = f"{score}/{total}"
            break
    with open(QUIZ_FILE, "w") as f:
        json.dump(quizzes, f, indent=4)

# ── AI FUNCTION ───────────────────────────────────────────────────────────────
def ask_ai(system, user):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user}
        ]
    )
    return response.choices[0].message.content

def generate_quiz(topic, difficulty, num_questions):
    system = f"""You are an expert quiz generator.
Generate exactly {num_questions} multiple choice questions about {topic}.
Difficulty level: {difficulty}

Format EXACTLY like this (no extra text):

Q1. [Question text]
a) [Option]
b) [Option]
c) [Option]
d) [Option]
ANSWER: [a/b/c/d]

Q2. [Question text]
a) [Option]
b) [Option]
c) [Option]
d) [Option]
ANSWER: [a/b/c/d]

Make questions test real understanding, not just memorization.
For {difficulty} difficulty:
- easy: basic definitions and facts
- medium: application and concepts
- hard: analysis and complex scenarios"""

    return ask_ai(system, f"Generate {num_questions} {difficulty} questions about: {topic}")

# ── PARSE QUIZ ────────────────────────────────────────────────────────────────
def parse_quiz(quiz_text):
    questions = []
    lines = quiz_text.strip().split('\n')
    current_q = None
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        if line.startswith('Q') and '. ' in line:
            if current_q:
                questions.append(current_q)
            current_q = {
                "question": line.split('. ', 1)[1],
                "options": [],
                "answer": ""
            }
        elif line.startswith(('a)', 'b)', 'c)', 'd)')):
            if current_q:
                current_q["options"].append(line)
        elif line.startswith('ANSWER:'):
            if current_q:
                current_q["answer"] = line.split('ANSWER:')[1].strip().lower()
    
    if current_q:
        questions.append(current_q)
    
    return questions

# ── LOADING ───────────────────────────────────────────────────────────────────
def loading(msg="Generating quiz"):
    print(f"\n{YELLOW}⏳ {msg}", end='', flush=True)
    for _ in range(5):
        time.sleep(0.4)
        print(".", end='', flush=True)
    print(f"{RESET}\n")

# ── PRINT HEADER ──────────────────────────────────────────────────────────────
def print_header():
    os.system('cls' if os.name == 'nt' else 'clear')
    quizzes = load_quizzes()
    print(f"\n{BOLD}{CYAN}{'='*58}{RESET}")
    print(f"{BOLD}{CYAN}   📝  CLI Quiz Generator{RESET}")
    print(f"{BOLD}{CYAN}   Test yourself on any topic{RESET}")
    print(f"{BOLD}{CYAN}   {len(quizzes)} quizzes saved{RESET}")
    print(f"{BOLD}{CYAN}{'='*58}{RESET}\n")

def print_menu():
    print(f"{BOLD}What do you want to do?{RESET}\n")
    print(f"  {GREEN}{BOLD}1.{RESET} 🎯  Generate a new quiz")
    print(f"  {CYAN}{BOLD}2.{RESET} 📚  Take a saved quiz")
    print(f"  {YELLOW}{BOLD}3.{RESET} 📊  View quiz history")
    print(f"  {DIM}4.  🚪  Exit{RESET}")
    print(f"\n{DIM}{'─'*58}{RESET}")

# ── TAKE QUIZ ─────────────────────────────────────────────────────────────────
def take_quiz(questions, quiz_id=None):
    score = 0
    total = len(questions)
    
    # Shuffle questions
    quiz_copy = questions.copy()
    random.shuffle(quiz_copy)
    
    print(f"\n{BOLD}{GREEN}{'='*58}{RESET}")
    print(f"{BOLD}{GREEN}   Starting Quiz — {total} Questions{RESET}")
    print(f"{BOLD}{GREEN}{'='*58}{RESET}\n")
    
    for i, q in enumerate(quiz_copy, 1):
        print(f"{BOLD}{CYAN}Question {i}/{total}:{RESET}")
        print(f"{q['question']}\n")
        
        # Shuffle options
        options = q['options'].copy()
        random.shuffle(options)
        
        for opt in options:
            print(f"  {opt}")
        
        print()
        user_answer = input(f"{BOLD}Your answer (a/b/c/d): {RESET}").strip().lower()
        
        if user_answer == q['answer']:
            print(f"{GREEN}✓ Correct!{RESET}\n")
            score += 1
        else:
            correct_opt = [opt for opt in q['options'] if opt.startswith(q['answer'])][0]
            print(f"{RED}✗ Wrong. Correct answer: {correct_opt}{RESET}\n")
        
        if i < total:
            input(f"{DIM}Press Enter for next question...{RESET}")
            print(f"\n{DIM}{'─'*58}{RESET}\n")
    
    # Results
    percentage = (score / total) * 100
    print(f"{BOLD}{CYAN}{'='*58}{RESET}")
    print(f"{BOLD}{CYAN}   Quiz Complete!{RESET}")
    print(f"{BOLD}{CYAN}{'='*58}{RESET}\n")
    print(f"{BOLD}Score: {score}/{total} ({percentage:.0f}%){RESET}")
    
    if percentage >= 80:
        print(f"{GREEN}🏆 Excellent! You mastered this topic!{RESET}")
    elif percentage >= 60:
        print(f"{YELLOW}👍 Good job! Keep practicing.{RESET}")
    else:
        print(f"{RED}📚 Keep studying. You'll get it!{RESET}")
    
    print()
    
    if quiz_id:
        update_quiz_score(quiz_id, score, total)

# ── GENERATE NEW QUIZ ─────────────────────────────────────────────────────────
def generate_new_quiz():
    print(f"\n{BOLD}{GREEN}── Generate New Quiz ─────────────────────────────────{RESET}\n")
    
    topic = input(f"{BOLD}Topic (e.g. Python Functions, RAG Systems): {RESET}").strip()
    if not topic:
        print(f"{RED}❌ Topic required.{RESET}\n")
        return
    
    print(f"\n{BOLD}Difficulty:{RESET}")
    print(f"  1. Easy")
    print(f"  2. Medium")
    print(f"  3. Hard")
    diff_choice = input(f"\n{BOLD}Choose (1-3): {RESET}").strip()
    
    difficulty_map = {"1": "easy", "2": "medium", "3": "hard"}
    difficulty = difficulty_map.get(diff_choice, "medium")
    
    num_questions = input(f"\n{BOLD}Number of questions (default 5): {RESET}").strip()
    num_questions = int(num_questions) if num_questions.isdigit() else 5
    
    loading(f"Generating {num_questions} {difficulty} questions about {topic}")
    
    quiz_text = generate_quiz(topic, difficulty, num_questions)
    questions = parse_quiz(quiz_text)
    
    if len(questions) == 0:
        print(f"{RED}❌ Failed to generate quiz. Try again.{RESET}\n")
        return
    
    print(f"{GREEN}✅ Generated {len(questions)} questions!{RESET}\n")
    
    action = input(f"{BOLD}Take quiz now? (yes/no): {RESET}").strip().lower()
    
    quiz = save_quiz(topic, difficulty, questions)
    
    if action == "yes":
        take_quiz(questions, quiz['id'])
    else:
        print(f"{GREEN}✅ Quiz saved! Take it anytime from the menu.{RESET}\n")

# ── VIEW HISTORY ──────────────────────────────────────────────────────────────
def view_history():
    quizzes = load_quizzes()
    if not quizzes:
        print(f"\n{YELLOW}📭 No quizzes yet. Generate one first!{RESET}\n")
        return
    
    print(f"\n{BOLD}{CYAN}── Quiz History ──────────────────────────────────────{RESET}\n")
    for q in reversed(quizzes):
        score_display = q['score'] if q['score'] else "Not taken yet"
        print(f"{BOLD}#{q['id']} — {q['topic']}{RESET}")
        print(f"  {DIM}Difficulty: {q['difficulty']} | {len(q['questions'])} questions | {q['date']}{RESET}")
        print(f"  {GREEN}Score: {score_display}{RESET}\n")

# ── TAKE SAVED QUIZ ───────────────────────────────────────────────────────────
def take_saved_quiz():
    quizzes = load_quizzes()
    if not quizzes:
        print(f"\n{YELLOW}📭 No quizzes yet!{RESET}\n")
        return
    
    view_history()
    
    try:
        quiz_id = int(input(f"{BOLD}Enter quiz # to take: {RESET}").strip())
        quiz = next((q for q in quizzes if q["id"] == quiz_id), None)
        if not quiz:
            print(f"{RED}❌ Quiz not found.{RESET}\n")
            return
        
        print(f"\n{BOLD}{CYAN}Topic: {quiz['topic']}{RESET}")
        print(f"{DIM}Difficulty: {quiz['difficulty']} | {len(quiz['questions'])} questions{RESET}\n")
        
        input(f"{DIM}Press Enter to start...{RESET}")
        take_quiz(quiz['questions'], quiz['id'])
        
    except ValueError:
        print(f"{RED}❌ Invalid input.{RESET}\n")

# ── MAIN ──────────────────────────────────────────────────────────────────────
def main():
    print_header()
    
    while True:
        print_menu()
        choice = input(f"\n{BOLD}Enter choice (1-4): {RESET}").strip()
        
        if choice == "1":
            generate_new_quiz()
        elif choice == "2":
            take_saved_quiz()
        elif choice == "3":
            view_history()
        elif choice == "4":
            print(f"\n{GREEN}👋 Goodbye! Keep studying! 🚀{RESET}\n")
            break
        else:
            print(f"\n{RED}❌ Invalid choice. Enter 1-4.{RESET}\n")
        
        input(f"\n{DIM}Press Enter to continue...{RESET}")
        print_header()

if __name__ == "__main__":
    main()