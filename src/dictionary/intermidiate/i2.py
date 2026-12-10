# Given this dictionary:
# Your task:
# marks = {'Amit': 80, 'Priya': 90, 'Rahul': 80, 'Sneha': 70, 'Vijay': 90}
# Count how many students received each distinct mark.

marks = {
    'Amit': 80,
    'Priya': 90,
    'Rahul': 80,
    'Sneha': 70,
    'Vijay': 90
}

count = {}

for mark in marks.values():
    count[mark] = count.get(mark, 0) + 1

print(count)
