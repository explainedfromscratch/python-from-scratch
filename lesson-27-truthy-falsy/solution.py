# Lesson 27 solutions. Try the tasks yourself first!

# Task 1 (Easy)
print(bool(0), bool(""), bool("hello"))

# Task 2 (Easy)
name = ""
if not name:
    print("Name is missing")

# Task 3 (Easy)
print(bool(" "), bool(""))

# Task 4 (Medium)
name = input("Name? ").strip()
if name:
    print(f"Hi {name}!")
else:
    print("Hi friend!")

# Task 5 (Medium)
x = None
print(x is None)

# Task 6 (Medium)
amount = 0
if amount is not None:
    print(f"Paid {amount}")
else:
    print("Nothing entered")

# Task 7 (Challenge)
nickname = input("Nickname: ").strip()
display = nickname if nickname else "Asha"
print(display)

# Task 8 (Challenge)
a = "yes"
b = ""
c = "no"
print(bool(a) + bool(b) + bool(c))
