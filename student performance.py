print("===== STUDENT PERFORMANCE SYSTEM =====")

name = input("Enter Student Name: ")

english = float(input("Enter English Marks: "))
maths = float(input("Enter Maths Marks: "))
science = float(input("Enter Science Marks: "))

total = english + maths + science
average = total / 3

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print("\n===== STUDENT REPORT =====")
print("Name:", name)
print("English:", english)
print("Maths:", maths)
print("Science:", science)
print("Total Marks:", total)
print("Average:", round(average, 2))
print("Grade:", grade)

if average >= 50:
    print("Result: PASS")
else:
    print("Result: FAIL")