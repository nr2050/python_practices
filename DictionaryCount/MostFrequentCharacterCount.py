word = "success"

frequency = {}

for char in word:
    frequency[char] = frequency.get(char, 0) + 1

maxCount = 1
maxCountChar = "z"
for char in frequency:
    if frequency[char] > maxCount:
        maxCount = frequency[char]
        maxCountChar = char

print(f"max counnt is for {maxCountChar} is {maxCount}")
