# Given
# data = {'a': 10,'b': 20,'c': 10,'d': 30,'e': 20}
# Your task: Find and print all duplicate values in the dictionary.

data = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}
duplicate = []
seen = set()

for value in data.values():
    if value in seen:
        if value not in duplicate:
            duplicate.append(value)
    else:
        seen.add(value)

print(duplicate)
