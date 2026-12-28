"""//Remember this rule for your coding test:
- Use dictionary[key] when you expect the key to exist.
- Use dictionary.get(key, default) when the key might be missing and you want a safe fallback.
"""

word = "swiss"
frequency = {}

for char in word:
    frequency[char] = frequency.get(char, 0) + 1

for char in word:
    if frequency[char] == 1:
        print(char)
        break
