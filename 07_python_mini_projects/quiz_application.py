
# Project 3: Quiz Application

# Store questions and answers using a dictionary
questions = [
    {
        "question": "1. Which language are we learning?",
        "options": ["A. Java", "B. Python", "C. C++", "D. HTML"],
        "answer": "B"
    },
    {
        "question": "2. Which function displays output in Python?",
        "options": ["A. input()", "B. scan()", "C. print()", "D. show()"],
        "answer": "C"
    },
    {
        "question": "3. Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. Float", "D. Boolean"],
        "answer": "D"
    },
    {
        "question": "4. Which symbol is used for multiplication?",
        "options": ["A. +", "B. *", "C. /", "D. -"],
        "answer": "B"
    },
    {
        "question": "5. Which keyword is used to define a function?",
        "options": ["A. function", "B. create", "C. def", "D. class"],
        "answer": "C"
    }
]

# Initialize the score
score = 0

print("================================")
print("       PYTHON QUIZ GAME")
print("================================")

# Loop through all questions
for question in questions:

    print("\n" + question["question"])

    # Display options
    for option in question["options"]:
        print(option)

    # Take answer from user
    user_answer = input("\nEnter your answer (A/B/C/D): ").upper()

    # Check answer
    if user_answer == question["answer"]:
        print("Correct Answer!")
        score += 1

    else:
        print("Wrong Answer!")
        print("Correct answer:", question["answer"])

# Display final result
print("\n================================")
print("           QUIZ RESULT")
print("================================")

print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)

percentage = (score / len(questions)) * 100

print("Your Score:", percentage, "%")

if percentage >= 80:
    print("Excellent Performance!")

elif percentage >= 50:
    print("Good Job! Keep Practising.")

else:
    print("Keep Learning and Try Again!")

print("Thank you for playing!")
