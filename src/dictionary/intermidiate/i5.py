# Given
# original = {"a": 1, "b": 2, "c": 3, "d": 4}
# Your task: Reverse the dictionary's key-value pairs so that values become
# keys and keys become values.

original = {"a": 1, "b": 2, "c": 3, "d": 4}

inverted = {}

for key, value in original.items():
    inverted[value] = key

for key, value in inverted.items():
    print(f"{key} : {value}")
