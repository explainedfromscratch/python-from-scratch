# Lesson 26 solutions. Try the tasks yourself first!

# Task 1 (Easy)
age = 25
print(age >= 18 and age <= 60)

# Task 2 (Easy)
day = "Sunday"
print(day == "Saturday" or day == "Sunday")

# Task 3 (Easy)
x = 5
if x == 1 or x == 2:
    print("matched")
else:
    print("no match")

# Task 4 (Medium)
user = input("Username: ")
password = input("Password: ")
if user == "asha" and password == "python123":
    print("Welcome")
else:
    print("Try again")

# Task 5 (Medium)
is_raining = False
if not is_raining:
    print("No umbrella needed")

# Task 6 (Medium)
age = int(input("Age? "))
student = input("Student (yes/no)? ") == "yes"
if age < 12 or age >= 65 or student:
    print("Half price")
else:
    print("Full price")

# Task 7 (Challenge)
print((True or False) and False)

# Task 8 (Challenge)
year = int(input("Year: "))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print("leap year")
else:
    print("not a leap year")
