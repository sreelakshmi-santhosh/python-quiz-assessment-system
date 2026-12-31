import csv
import random
import json

name = input("Enter your name: ")
score=0
correct=0
incorrect=0

with open("questions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    questions = list(reader)

print("\nWelcome to Python Quiz!\n")
print("Select Difficulty: ")
print("1.Beginner (20 questions)")
print("2.Intermediate (15 questions)")
print("3.Advanced (10 questions)")

difficulty = input("Enter your choice (1-3):").strip()

# Filter questions based on difficulty
if difficulty == "1":
    questions = [q for q in questions if q["difficulty"] == "Beginner"]
elif difficulty == "2":
    questions = [q for q in questions if q["difficulty"] == "Intermediate"]
elif difficulty == "3":
    questions = [q for q in questions if q["difficulty"] == "Advanced"]
else:
    print("Invalid choice! Please select a valid difficulty level.")
    raise SystemExit

random.shuffle(questions)

while True:
    try:
        num_questions = int(input("\nEnter number of questions you want to attempt: ").strip())
        if 1 <= num_questions <= len(questions):
            break
        else:
            print("Please enter a number between 1 and", len(questions))
    except ValueError:
            print("Invalid input! Please enter a valid number.")

selected_questions = questions[:num_questions]


for item in selected_questions:
    print(item["question"])
    print("a)", item["option_a"])
    print("b)", item["option_b"])
    print("c)", item["option_c"])
    print("d)", item["option_d"])

    correct_answers = item["answer"]
    answer=input("\nChoose your answer: \n").lower().strip()

    while answer not in ["a","b","c","d"]:
        answer = input("Choose a valid option: ").lower().strip()

    if answer == correct_answers:
        print("correct answer!\n")
        score+=1
        correct+=1
    else:
        print("Incorrect answer!")
        incorrect+=1
        print("correct answer is: ",correct_answers,"\n")
    

total_questions = len(selected_questions)
percentage = (score/total_questions)*100
print("Quiz Results ")
print("score:" ,score,"/",total_questions)
print("percentage:" ,percentage, "%")
print("Correct answers: ",correct)
print("Incorrect answers: ",incorrect)

result = {
    "name": name,
    "difficulty": difficulty,
    "score": score,
    "total_questions": total_questions,
    "percentage": percentage
}
try:
    with open("results.json", "r") as file:
        results = json.load(file)
except FileNotFoundError:
    results = []
results.append(result)
with open("results.json", "w") as file:
    json.dump(results, file,indent=4)