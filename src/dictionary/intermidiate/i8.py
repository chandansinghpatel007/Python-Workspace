# Given:
# marks = {'Math': 80,'Science': 90,'English': 70,'Java': 95}
# Your task:
# 1. Calculate the total marks.
# 2. Calculate the average marks.
# 3. Display both results.

marks = {"Math": 80, "Science": 90, "English": 70, "Java": 95}

totalMark = 0
count = 0

for mark in marks.values():
    totalMark += mark
    count += 1

print("Total Marks:", totalMark)
print("Average Marks:", totalMark / count)
