import json

quiz = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which language is used for web pages?",
        "options": ["Python", "Java", "HTML", "C++"],
        "answer": "HTML"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Process Unit",
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Power Unit"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which one is a database?",
        "options": ["Python", "MySQL", "HTML", "CSS"],
        "answer": "MySQL"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/* */", "<!-- -->"],
        "answer": "#"
    }
]

score = 0

print("\n===== PYTHON QUIZ =====\n")

for index, q in enumerate(quiz, start=1):
    print(f"Q{index}. {q['question']}")

    for i, option in enumerate(q["options"], start=1):
        print(f"   {i}. {option}")

    user_choice = input("Enter your answer (1-4): ")

    if not user_choice.isdigit() or int(user_choice) not in range(1, 5):
        print("Invalid choice. Question skipped.\n")
        continue

    selected_answer = q["options"][int(user_choice) - 1]

    if selected_answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print("❌ Wrong answer.")
        print(f"   The correct answer is: {q['answer']}\n")

# Result
percentage = (score / len(quiz)) * 100

result = {
    "total_questions": len(quiz),
    "correct_answers": score,
    "percentage": percentage
}

# Save result to JSON
with open("quiz_result.json", "w") as file:
    json.dump(result, file, indent=4)

print("===== QUIZ COMPLETED =====")
print(f"Score: {score}/{len(quiz)}")
print(f"Percentage: {percentage}%")
print("Result saved to quiz_result.json")

