word = "banana"
frequency = {}

for char in word:
    frequency[char] = frequency.get(char, 0) + 1
print("Count of 'a' is " + str(frequency["a"]))
