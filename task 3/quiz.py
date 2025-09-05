# Quiz App with Score Tracking

quiz_data = [
    {
        "question": "What is the capital of France?",
        "options": ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
        "answer": "C"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["A. Python", "B. JavaScript", "C. C++", "D. Java"],
        "answer": "B"
    },
    {
        "question": "What does OOP stand for?",
        "options": ["A. Object Oriented Programming", "B. Only Old Python",
                    "C. Overloaded Operator Program", "D. None of the above"],
        "answer": "A"
    },
    {
        "question": "Which of the following is a Python library for data analysis?",
        "options": ["A. numpy", "B. pandas", "C. matplotlib", "D. all of the above"],
        "answer": "D"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. def", "B. function", "C. fun", "D. define"],
        "answer": "A"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. /* */", "D. <!-- -->"],
        "answer": "B"
    },
    {
        "question": "What is the default return type of a function in Python if no return is given?",
        "options": ["A. 0", "B. None", "C. False", "D. Null"],
        "answer": "B"
    },
    {
        "question": "Which of these is not a core data type in Python?",
        "options": ["A. Lists", "B. Tuples", "C. Class", "D. Dictionary"],
        "answer": "C"
    },
    {
        "question": "Which operator is used for exponentiation in Python?",
        "options": ["A. ^", "B. **", "C. pow", "D. exp"],
        "answer": "B"
    },
    {
        "question": "What is the correct file extension for Python files?",
        "options": ["A. .pyth", "B. .pt", "C. .py", "D. .p"],
        "answer": "C"
    }
]


def run_quiz():
    print("=== Quiz App ===")
    score = 0

    for i, q in enumerate(quiz_data, 1):
        print(f"\nQ{i}. {q['question']}")
        for option in q["options"]:
            print(option)

        answer = input("Your answer (A/B/C/D): ").strip().upper()

        if answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer is {q['answer']}")

    print("\n=== Quiz Finished ===")
    print(f"Your Score: {score}/{len(quiz_data)}")
    percentage = (score / len(quiz_data)) * 100
    print(f"Percentage: {percentage:.2f}%")

    if percentage == 100:
        print("🎉 Excellent! Perfect score!")
    elif percentage >= 60:
        print("👍 Good job! You passed.")
    else:
        print("⚠ Keep practicing!")


if __name__ == "__main__":
    run_quiz()
