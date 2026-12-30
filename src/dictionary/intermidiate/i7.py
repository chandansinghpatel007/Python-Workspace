# Given:
#  students = {"Rahul": 75, "Amit": 45, "Sneha": 90, "Priya": 55, "Karan": 35}
# Your task: Create a new dictionary containing only students who scored 60 or
# above.

students = {"Rahul": 75, "Amit": 45, "Sneha": 90, "Priya": 55, "Karan": 35}

passed_students = {}

for name, mark in students.items():
    if mark >= 60:
        passed_students[name] = mark

print(passed_students)
