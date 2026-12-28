word1 = "listen"
word2 = "silent"


def are_anagrams(word1, word2):
    # Remove spaces and convert to lowercase
    word1 = word1.replace(" ", "").lower()
    word2 = word2.replace(" ", "").lower()

    # Sort the letters of both words and compare
    return sorted(word1) == sorted(word2)


print(are_anagrams(word1, word2))
