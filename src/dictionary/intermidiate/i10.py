# Given:
#     scores = {'Rahul': 85,'Amit': 70,'Sneha': 96,'Priya': 88}
# Your task: Create a new dictionary named sorted_scores by sorting the
# dictionary values in ascending order.

scores = {"Rahul": 85, "Amit": 70, "Sneha": 96, "Priya": 88}

sorted_items = sorted(scores.items(), key=lambda item: item[1])

sorted_scores = {}

for key, value in sorted_items:
    sorted_scores[key] = value

print(sorted_scores)
