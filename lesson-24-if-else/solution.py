# Lesson 24 solutions. Try the tasks yourself first!

# Task 1 (Easy)
mark = 35
if mark >= 40:
    print("pass")
else:
    print("fail")

# Task 2 (Easy)
x = 3
if x > 1:
    print("yes")

# Task 3 (Easy)
n = 14
if n % 2 == 0:
    print("even")
else:
    print("odd")

# Task 4 (Medium)
age = int(input("Age? "))
if age >= 18:
    print("You can vote")
else:
    print("Not yet")

# Task 5 (Medium)
password = input("Password: ")
if password == "python123":
    print("Welcome")
else:
    print("Wrong password")

# Task 6 (Medium)
t = 31
if t > 30:
    print("hot")
else:
    print("nice")
print("Have a good day")

# Task 7 (Challenge)
a = int(input("First: "))
b = int(input("Second: "))
if a > b:
    print(a)
else:
    print(b)

# Task 8 (Challenge)
word = input("Word: ")
if word == word[::-1]:
    print("palindrome")
else:
    print("not a palindrome")
