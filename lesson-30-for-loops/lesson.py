# Lesson 30: for loops
# A for loop points a name at each item, one by one, and runs the indented block every time.

for letter in "cat":
    print(letter)         # runs 3 times: c, a, t
print("done")             # not indented: runs once, after the loop

total = 0
for ch in "abc":
    total = total + 1     # once for every letter
print(total)              # 3
