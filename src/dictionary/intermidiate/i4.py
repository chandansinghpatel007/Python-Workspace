# Find the highest score in Given this dictionary:
# scores = {'Amit': 85, 'Priya': 92, 'Rahul': 78, 'Sneha': 96, 'Vijay': 88}
# Your task: Find the student with the highest score and print their name
# and score.

scores = {"Amit": 85, "Priya": 92, "Rahul": 78, "Sneha": 96, "Vijay": 88}

highest_scorer = None
highest_score = 0

for name, score in scores.items():
    if score > highest_score:
        highest_score = score
        highest_scorer = name

print("Highest scorer:", highest_scorer)
print("Score:", highest_score)
