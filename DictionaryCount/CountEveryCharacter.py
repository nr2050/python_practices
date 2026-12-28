word = "apple"
frequency = {}
for char in word:
    frequency[char] = frequency.get(char, 0) + 1

for char in frequency:
    print(f"count for {char} is {frequency[char]}")
