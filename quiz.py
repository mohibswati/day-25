import csv

questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. London", "B. Berlin", "C. Paris", "D. Rome"],
        "answer": "C"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["A. Python", "B. Java", "C. PHP", "D. All of the above"],
        "answer": "D"
    },
    {
        "question": "Who developed Python?",
        "options": ["A. Dennis Ritchie", "B. Guido van Rossum", "C. James Gosling", "D. Bjarne Stroustrup"],
        "answer": "B"
    },
    {
        "question": "Which data type is immutable in Python?",
        "options": ["A. List", "B. Dictionary", "C. Tuple", "D. Set"],
        "answer": "C"
    }
]

score = 0
answers = []

print("🧠 Welcome to the Python Quiz Game!\n")

for idx, q in enumerate(questions, 1):
    print(f"Q{idx}: {q['question']}")
    for opt in q['options']:
        print(opt)
    user_answer = input("Your answer (A/B/C/D): ").strip().upper()

    correct = user_answer == q["answer"]
    answers.append([q["question"], user_answer, q["answer"], "Correct" if correct else "Wrong"])

    if correct:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer was {q['answer']}.\n")

# Final Score
print(f"🎯 Quiz Finished! Your score: {score}/{len(questions)}")

# Save Results to CSV
with open("quiz_results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Question", "Your Answer", "Correct Answer", "Result"])
    writer.writerows(answers)

print("📝 Your results have been saved to 'quiz_results.csv'.")
