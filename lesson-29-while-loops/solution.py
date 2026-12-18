# Lesson 29 solutions. Try the tasks yourself first!

# Task 1 (Easy)
n = 1
while n <= 5:
    print(n)
    n += 1

# Task 2 (Easy)
n = 10
while n > 0:
    print(n)
    n -= 1
print("Go!")

# Task 3 (Easy)
n = 1
while n <= 3:
    print(n)
    n += 1

# Task 4 (Medium)
n = 1
rounds = 0
while n <= 1000:
    n *= 2
    rounds += 1
print(n, rounds)

# Task 5 (Medium)
password = ""
while password != "python123":
    password = input("Password: ")
print("Welcome!")

# Task 6 (Medium)
n = 1
total = 0
while n <= 100:
    total += n
    n += 1
print(total)

# Task 7 (Challenge)
total = 0
n = int(input("Number: "))
while n != 0:
    total += n
    n = int(input("Number: "))
print(total)

# Task 8 (Challenge)
n = 90210
digits = 0
while n > 0:
    n //= 10
    digits += 1
print(digits)
