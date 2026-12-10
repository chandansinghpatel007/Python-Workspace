# Given these dictionaries:dict1 = {'a': 1, 'b': 2}
# dict2 = {'c': 3, 'd': 4}
# Your task: Merge both dictionaries into a new dictionary named merged.

dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}

merged = {}

for key, value in dict1.items():
    merged[key] = value

for key, value in dict2.items():
    merged[key] = value

print(merged)
