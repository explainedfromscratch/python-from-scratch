# Lesson 22 solutions. Try the tasks yourself first!

# Task 1 (Easy)
a = int(input("First: "))
b = int(input("Second: "))
print(a + b)

# Task 2 (Easy)
name = input("Name? ")
print(f"Hello, {name}!")

# Task 3 (Easy)
n = int(input("Number: "))
print(n * 3)

# Task 4 (Medium)
price = float(input("Price: "))
print(round(price * 1.18, 2))

# Task 5 (Medium)
year = int(input("Birth year: "))
print(2027 - year)

# Task 6 (Medium)
name = input("Name? ").strip().title()
print(f"Hi {name}!")

# Task 7 (Challenge)
mins = int(input("Minutes: "))
print(f"{mins // 60} h {mins % 60} min")

# Task 8 (Challenge)
word = input("Word: ")
print(word[::-1].upper())
