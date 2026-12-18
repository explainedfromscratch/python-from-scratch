# Lesson 17: String indexing
# Every character has an index. The first index is 0.
# Negative indexes count from the end: -1 is the last character.

word = "Python"
print(word[0], word[-1])      # P n
print(word[1])                # y
print(word[5])                # n  (6 letters -> indexes 0 to 5)
print(word[-2])               # o
print(word[len(word) - 1])    # n  (the long way to get the last letter)

first = "Asha"
last = "Rao"
print(first[0] + last[0])     # AR (initials)

# There is no index 6 in "Python". Remove the # to see the IndexError:
# print(word[6])
