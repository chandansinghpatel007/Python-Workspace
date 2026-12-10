# Given this dictionary: student = {'name': 'Chandan', 'age': 20, 'course': 'Python'}
# Your task:
# 1. Check whether the key 'name' exists.
# 2. Check whether the key 'city' exists.
# 3. Print an appropriate message for each check.

student = {
    'name': 'Chandan',
    'age': 21,
    'course': 'Python'
}

if 'name' in student:
    print("The key 'name' exists.")
else:
    print("The key 'name' does not exist.")

if 'city' in student:
    print("The key 'city' exists.")
else:
    print("The key 'city' does not exist.")
