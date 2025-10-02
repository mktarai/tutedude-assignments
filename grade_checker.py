# Grade Checker Program

# Take user input for score
score = int(input("Enter your score (0-100): "))

# Check the score and print the corresponding grade
if score >= 90:
    grade = "A"
elif score >= 80 and score < 90:
    grade = "B"
elif score >= 70 and score < 80:
    grade = "C"
elif score >= 60 and score < 70:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")