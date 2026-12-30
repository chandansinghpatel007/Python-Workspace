# Given:
# students = {
#     101: {'name': 'Rahul', 'age': 21, 'marks': 85},
#     102: {'name': 'Amit', 'age': 22, 'marks': 90},
#     103: {'name': 'Sneha', 'age': 20, 'marks': 95}
# }
# Your task: Perform the following operations:
# 1. Print all student names.
# 2. Print the marks of student ID 102.
# 3. Add a new student with ID 104, name Priya, age 23, and marks 88.
# 4. Update Rahul's marks from 85 to 92.

students = {
    101: {"name": "Rahul", "age": 21, "marks": 85},
    102: {"name": "Amit", "age": 22, "marks": 90},
    103: {"name": "Sneha", "age": 20, "marks": 95},
}

# 1. Print all student names
print("Student Names:")
for student in students.values():
    print(student["name"])

# 2. Print marks of student ID 102
print("\nStudent 102 Marks:", students[102]["marks"])

# 3. Add a new student
students[104] = {"name": "Priya", "age": 23, "marks": 88}

# 4. Update Rahul's marks
students[101]["marks"] = 92

# Display updated dictionary
print("\nUpdated Dictionary:")

print(students)
