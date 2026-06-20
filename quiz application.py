score = 0

print("===== PYTHON QUIZ APPLICATION =====")

# Question 1
print("\n1. What is the capital of India?")
answer = input("Your answer: ")

if answer.lower() == "new delhi":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is New Delhi.")

# Question 2
print("\n2. Which language is used for Python programming?")
answer = input("Your answer: ")

if answer.lower() == "python":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Python.")

# Question 3
print("\n3. What is 5 + 3?")
answer = input("Your answer: ")

if answer == "8":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is 8.")

# Question 4
print("\n4. Which planet is known as the Red Planet?")
answer = input("Your answer: ")

if answer.lower() == "mars":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Mars.")

# Question 5
print("\n5. How many days are there in a week?")
answer = input("Your answer: ")

if answer == "7":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is 7.")

# Final Result
print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/ 5")

if score == 5:
    print("Excellent!")
elif score >= 3:
    print("Good Job!")
else:
    print("Keep Practicing!")