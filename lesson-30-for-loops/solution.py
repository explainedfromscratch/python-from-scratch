# Lesson 30 solutions. Try the tasks yourself first!

# Task 1 (Easy)
for letter in "python":
    print(letter)

# Task 2 (Easy)
for letter in "cat":
    print(letter)

# Task 3 (Easy)
count = 0
for ch in "banana":
    count += 1
print(count)

# Task 4 (Medium)
word = "education"
vowels = 0
for ch in word:
    if ch in "aeiou":
        vowels += 1
print(vowels)

# Task 5 (Medium)
for ch in "cat":
    print(ch.upper())

# Task 6 (Medium)
word = input("Word: ")
result = ""
for ch in word:
    result = result + ch * 2
print(result)

# Task 7 (Challenge)
rev = ""
for ch in "hello":
    rev = ch + rev
print(rev)

# Task 8 (Challenge)
count = 0
for ch in "banana":
    if ch == "a":
        count += 1
print(count)
