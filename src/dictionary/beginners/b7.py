# Given this dictionary: student = {'name': 'Chandan', 'age': 20, 'course': 'Python'}
# Your task:
# 1. Retrieve the 'name' value using get().
# 2. Retrieve the 'city' value using get().
# 3. For the missing 'city' key, display 'Not available' instead of None.

student = {
    'name': 'Chandan',
    'age': 21,
    'course': 'Python'
}

print(student.get('name','Not available'))
print(student.get('city','Not available'))