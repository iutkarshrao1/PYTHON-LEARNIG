
questions = [
    {
        "question": "Which language are we learning?",
        "options": ["A. Java", "B. Python", "C. C++", "D. HTML"],
        "answer": "B"
    },
    {
        "question": "Which keyword defines a function?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. list", "D. bool"],
        "answer": "D"
    },
    {
        "question": "Which symbol is used for comments?",
        "options": ["A. #", "B. @", "C. $", "D. &"],
        "answer": "A"
    },
    {
        "question": "Which loop is used for iteration?",
        "options": ["A. if", "B. for", "C. def", "D. try"],
        "answer": "B"
    }
]

score = 0

print("===== PYTHON QUIZ =====")

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Your Answer: ").upper()

    if answer == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")

print("\n===== RESULT =====")
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)
print("Percentage:", score / len(questions) * 100, "%")
