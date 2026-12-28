word = "swiss"
frequency = {}

for char in word:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print(frequency)

for char in frequency:
    if frequency[char] == 1:
        print(char)
        break
