# Given this dictionary:
# student = {'name': 'Chandan', 'age': 20, 'course': 'Python'}
# Your task:
# Use a for loop to print each key and its value in this format:

student = {
    'name': 'Chandan',
    'age': 21,
    'course': 'Python'
}

for key, value in student.items():
    print(f'{key} : {value}')
