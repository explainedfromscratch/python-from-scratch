# Lesson 25 solutions. Try the tasks yourself first!

# Task 1 (Easy)
score = 72
if score >= 90:
    print("A")
elif score >= 70:
    print("B")
elif score >= 50:
    print("C")
else:
    print("F")

# Task 2 (Easy)
score = 95
if score >= 90:
    print("A")
elif score >= 70:
    print("B")
elif score >= 50:
    print("C")

# Task 3 (Easy)
n = 7
print("even" if n % 2 == 0 else "odd")

# Task 4 (Medium)
t = int(input("Temperature: "))
if t > 30:
    print("hot")
elif t > 20:
    print("warm")
else:
    print("cool")

# Task 5 (Medium)
light = "yellow"
if light == "red":
    print("Stop")
elif light == "yellow":
    print("Slow down")
elif light == "green":
    print("Go")
else:
    print("Broken light")

# Task 6 (Medium)
age = int(input("Age? "))
status = "adult" if age >= 18 else "minor"
print(status)

# Task 7 (Challenge)
units = int(input("Units: "))
if units <= 100:
    rate = 3
elif units <= 200:
    rate = 5
else:
    rate = 8
print(units * rate)

# Task 8 (Challenge)
n = int(input("Number: "))
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")
