
from studybuddy.chains import make_quiz

result = make_quiz("Python Basics")

score = 0

print("\n===== STUDYBUDDY QUIZ =====\n")

for i, question in enumerate(result.questions, start=1):
    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index + 1}. {option}")

    answer = int(input("Enter your answer (1-4): "))

    if answer - 1 == question.correct_index:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:", question.options[question.correct_index])

print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/ 3")
